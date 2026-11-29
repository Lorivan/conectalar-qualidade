"""Mede latência local do dashboard e do registro de ocorrência.

Esta verificação usa Flask test_client e SQLite em memória. Não representa
latência de navegador, rede, PostgreSQL ou ambiente de produção.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import platform
import statistics
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

# Sobrescreve qualquer .env carregado pelo projeto antes da importação do app.
os.environ.update(
    {
        'APP_ENV': 'testing',
        'SECRET_KEY': 'sprint4-performance-local-only',
        'DATABASE_URL': 'sqlite:///:memory:',
        'AUTO_CREATE_DB': 'false',
        'DEBUG': 'false',
        'RATELIMIT_ENABLED': 'false',
    }
)

# Ao executar o arquivo diretamente, o Python inicia com `scripts/` no path.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import create_app, db  # noqa: E402
from app.models import Ocorrencia, Usuario  # noqa: E402


def percentile_nearest_rank(values: list[float], percentile: float) -> float:
    ordered = sorted(values)
    rank = max(1, math.ceil(percentile * len(ordered)))
    return ordered[rank - 1]


def git_revision() -> str | None:
    try:
        result = subprocess.run(
            ['git', 'rev-parse', 'HEAD'],
            check=True,
            capture_output=True,
            text=True,
            cwd=Path(__file__).resolve().parents[1],
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return result.stdout.strip()


def collect_latency(name: str, request, repetitions: int, warmups: int) -> dict:
    for _ in range(warmups):
        response = request()
        if response.status_code not in {200, 302}:
            raise RuntimeError(f'{name}: resposta inesperada no aquecimento: {response.status_code}')

    samples_ms = []
    statuses = set()
    for _ in range(repetitions):
        started = time.perf_counter_ns()
        response = request()
        elapsed_ms = (time.perf_counter_ns() - started) / 1_000_000
        if response.status_code not in {200, 302}:
            raise RuntimeError(f'{name}: resposta inesperada: {response.status_code}')
        samples_ms.append(elapsed_ms)
        statuses.add(response.status_code)

    p95_ms = percentile_nearest_rank(samples_ms, 0.95)
    return {
        'scenario': name,
        'repetitions': repetitions,
        'warmups': warmups,
        'status_codes': sorted(statuses),
        'min_ms': round(min(samples_ms), 3),
        'median_ms': round(statistics.median(samples_ms), 3),
        'p95_ms': round(p95_ms, 3),
        'max_ms': round(max(samples_ms), 3),
        'target_p95_ms': 2000,
        'local_p95_within_target': p95_ms <= 2000,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--records', type=int, default=1000, help='Ocorrências fictícias antes da medição.')
    parser.add_argument('--repetitions', type=int, default=30, help='Repetições por operação; mínimo 10.')
    parser.add_argument('--warmups', type=int, default=5, help='Repetições de aquecimento por operação.')
    args = parser.parse_args()

    if args.records < 1 or args.repetitions < 10 or args.warmups < 0:
        parser.error('--records deve ser >= 1, --repetitions >= 10 e --warmups >= 0.')

    app = create_app()
    app.config.update(TESTING=True, RATELIMIT_ENABLED=False)
    with app.app_context():
        db.create_all()
        user = Usuario(
            nome='Conta Fictícia de Desempenho',
            email='perf-sprint4@example.invalid',
            senha='nao-utilizada-pelo-script',
            unidade='TESTE',
            tipo='sindico',
        )
        db.session.add(user)
        db.session.flush()
        db.session.add_all(
            [
                Ocorrencia(
                    titulo=f'Ocorrência fictícia {index:05d}',
                    descricao='Registro sintético para medição de desempenho local.',
                    status=('Pendente', 'Em Andamento', 'Resolvido')[index % 3],
                    usuario_id=user.id,
                    data_criacao=datetime.now(),
                )
                for index in range(args.records)
            ]
        )
        db.session.commit()
        user_id = user.id

    client = app.test_client()
    csrf = 'sprint4-performance-csrf-token'
    with client.session_transaction() as session:
        session['usuario_id'] = user_id
        session['usuario_nome'] = 'Conta Fictícia de Desempenho'
        session['usuario_tipo'] = 'sindico'
        session['_csrf_token'] = csrf

    dashboard_result = collect_latency(
        'GET /dashboard',
        lambda: client.get('/dashboard'),
        repetitions=args.repetitions,
        warmups=args.warmups,
    )

    create_index = 0

    def create_occurrence():
        nonlocal create_index
        create_index += 1
        return client.post(
            '/nova-ocorrencia',
            data={
                'titulo': f'Medição Sprint 4 {create_index:04d}',
                'descricao': 'Ocorrência fictícia criada durante medição local.',
                '_csrf_token': csrf,
            },
        )

    create_result = collect_latency(
        'POST /nova-ocorrencia',
        create_occurrence,
        repetitions=args.repetitions,
        warmups=args.warmups,
    )

    print(
        json.dumps(
            {
                'measured_at': datetime.now().astimezone().isoformat(timespec='seconds'),
                'revision': git_revision(),
                'python': platform.python_version(),
                'platform': platform.platform(),
                'database': 'SQLite in-memory',
                'request_path': 'Flask test_client; no browser or network',
                'synthetic_records_before_measurement': args.records,
                'criterion_source': 'project performance requirement: P95 <= 2000 ms',
                'scope_note': (
                    'Diagnostic local result only. It does not verify PostgreSQL, browser/network '
                    'latency, deployment configuration, or production performance.'
                ),
                'scenarios': [dashboard_result, create_result],
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == '__main__':
    main()
