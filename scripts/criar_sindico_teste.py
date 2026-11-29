"""Create the initial test syndic user, guarded to the conecta_teste database."""

from getpass import getpass
from pathlib import Path
import sys

from sqlalchemy import create_engine, text

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config import Config  # noqa: E402 - raiz do projeto é adicionada acima para execução direta


EXPECTED_DATABASE = "conecta_teste"


def main() -> None:
    if Config.APP_ENV != "development":
        raise SystemExit("Abortado: APP_ENV precisa ser development.")
    if Config.AUTO_CREATE_DB:
        raise SystemExit("Abortado: defina AUTO_CREATE_DB=false antes de continuar.")

    engine = create_engine(
        Config.SQLALCHEMY_DATABASE_URI,
        connect_args={"connect_timeout": 4},
    )
    if engine.url.get_backend_name() != "postgresql":
        raise SystemExit("Abortado: o banco configurado não é PostgreSQL.")
    if engine.url.host not in {"localhost", "127.0.0.1", "::1"}:
        raise SystemExit("Abortado: o host configurado não é local.")
    with engine.connect() as connection:
        database_name = connection.execute(
            text("SELECT current_database()")
        ).scalar_one()
    if database_name != EXPECTED_DATABASE:
        raise SystemExit(
            f"Abortado: banco conectado é {database_name!r}; esperado {EXPECTED_DATABASE!r}."
        )

    print(f"Banco confirmado: {EXPECTED_DATABASE}")
    confirmation = input("Digite CRIAR SINDICO DE TESTE para continuar: ").strip()
    if confirmation != "CRIAR SINDICO DE TESTE":
        raise SystemExit("Operação cancelada.")

    name = input("Nome fictício: ").strip()
    email = input("E-mail fictício: ").strip().lower()
    unit = input("Unidade fictícia: ").strip()
    password = getpass("Senha de teste (mínimo 6 caracteres): ")
    if len(name) < 3 or "@" not in email or not unit or len(password) < 6:
        raise SystemExit("Dados inválidos; nenhum usuário foi criado.")

    from app import app, db
    from app.models import Usuario
    from app.services.auth_service import gerar_hash_senha

    with app.app_context():
        if Usuario.query.filter_by(email=email).first():
            raise SystemExit("Esse e-mail já existe; nenhum usuário foi criado.")
        user = Usuario(
            nome=name,
            email=email,
            senha=gerar_hash_senha(password),
            unidade=unit,
            tipo="sindico",
        )
        db.session.add(user)
        db.session.commit()
        print(f"Síndico de teste criado com id={user.id}; senha não exibida.")


if __name__ == "__main__":
    main()
