"""Testes contra um PostgreSQL real, indicado em TEST_DATABASE_URL.

As tabelas desse banco são apagadas: use um banco só para testes.
"""

import os
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import text

from controle_financeiro.config.banco import obter_engine
from controle_financeiro.config.configuracoes import obter_configuracoes
from controle_financeiro.interface.api import app

RAIZ = Path(__file__).parents[2]


@pytest.fixture(scope="session")
def alembic_config():
    url = os.environ.get("TEST_DATABASE_URL")
    if not url:
        pytest.skip("defina TEST_DATABASE_URL para rodar os testes de integração")
    with pytest.MonkeyPatch.context() as mp:
        mp.setenv("DATABASE_URL", url)
        obter_configuracoes.cache_clear()
        obter_engine.cache_clear()
        yield Config(RAIZ / "alembic.ini")
        obter_engine().dispose()


@pytest.fixture(scope="session")
def engine(alembic_config):
    command.downgrade(alembic_config, "base")
    command.upgrade(alembic_config, "head")
    return obter_engine()


@pytest.fixture
def cliente(engine):
    with engine.begin() as conexao:
        conexao.execute(text("TRUNCATE usuarios RESTART IDENTITY CASCADE"))
    with TestClient(app) as cliente:
        yield cliente


@pytest.fixture
def url_orcamento(cliente):
    resposta = cliente.post("/usuarios", json={"nome": "Ana", "email": "ana@example.com"})
    assert resposta.status_code == 201
    return f"/usuarios/{resposta.json()['id']}/orcamento"
