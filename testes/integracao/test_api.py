from concurrent.futures import ThreadPoolExecutor

import pytest
from alembic import command
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError


def test_migracoes_correspondem_aos_modelos(engine, alembic_config):
    command.check(alembic_config)


def test_usuario_comeca_com_orcamento_padrao(cliente, url_orcamento):
    assert cliente.get(url_orcamento).json() == {
        "percentuais": {
            "gastos_fixos": 35,
            "prazeres": 10,
            "conforto": 15,
            "metas": 10,
            "investimento": 25,
            "conhecimento": 5,
        },
        "total": 100,
        "disponivel": 0,
    }


def test_email_repetido(cliente, url_orcamento):
    resposta = cliente.post("/usuarios", json={"nome": "Outra", "email": "ANA@example.com"})
    assert resposta.status_code == 409


def test_alteracao_e_gravada(cliente, url_orcamento):
    resposta = cliente.patch(url_orcamento, json={"prazeres": 2.5, "investimento": 30})
    assert resposta.status_code == 200
    assert resposta.json()["disponivel"] == 2.5
    assert cliente.get(url_orcamento).json() == resposta.json()


def test_soma_acima_de_100_nao_altera_nada(cliente, url_orcamento):
    antes = cliente.get(url_orcamento).json()
    resposta = cliente.patch(url_orcamento, json={"metas": 5, "investimento": 31})
    assert resposta.status_code == 422
    assert "101.00%" in resposta.json()["detail"]
    assert cliente.get(url_orcamento).json() == antes


@pytest.mark.parametrize(
    "corpo",
    [{}, {"metas": None}, {"metas": -1}, {"metas": 1.234}, {"viagens": 1}],
)
def test_entrada_invalida(cliente, url_orcamento, corpo):
    assert cliente.patch(url_orcamento, json=corpo).status_code == 422


def test_usuario_inexistente(cliente):
    assert cliente.get("/usuarios/999/orcamento").status_code == 404
    assert cliente.patch("/usuarios/999/orcamento", json={"metas": 1}).status_code == 404


def test_banco_recusa_soma_acima_de_100(cliente, url_orcamento, engine):
    with pytest.raises(IntegrityError, match="ck_orcamentos_soma"):
        with engine.begin() as conexao:
            conexao.execute(text("UPDATE orcamentos SET metas = 10.01"))


def test_alteracoes_simultaneas_respeitam_o_limite(cliente, url_orcamento):
    cliente.patch(url_orcamento, json={"gastos_fixos": 25})  # sobra 10%
    corpos = [{"metas": 20}, {"conforto": 25}, {"prazeres": 20}, {"conhecimento": 15}]
    with ThreadPoolExecutor(4) as executor:
        respostas = executor.map(lambda c: cliente.patch(url_orcamento, json=c), corpos)
        codigos = sorted(r.status_code for r in respostas)
    assert codigos == [200, 422, 422, 422]
    assert cliente.get(url_orcamento).json()["total"] == 100
