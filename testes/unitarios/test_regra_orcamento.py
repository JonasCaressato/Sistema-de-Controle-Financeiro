from decimal import Decimal

import pytest

from controle_financeiro.modelos import PERCENTUAIS_PADRAO
from controle_financeiro.servicos.erros import PercentualNegativo, SomaAcimaDoLimite
from controle_financeiro.servicos.orcamentos import aplicar_alteracoes


def test_padrao_soma_exatamente_100():
    assert sum(PERCENTUAIS_PADRAO.values()) == 100


def test_troca_entre_categorias():
    novos = aplicar_alteracoes(
        PERCENTUAIS_PADRAO, {"prazeres": Decimal(5), "investimento": Decimal(30)}
    )
    assert novos["investimento"] == 30
    assert sum(novos.values()) == 100


def test_soma_pode_ficar_abaixo_de_100():
    novos = aplicar_alteracoes(PERCENTUAIS_PADRAO, {"prazeres": Decimal(0)})
    assert sum(novos.values()) == 90


def test_recusa_um_centesimo_acima():
    with pytest.raises(SomaAcimaDoLimite, match="100.01%"):
        aplicar_alteracoes(PERCENTUAIS_PADRAO, {"metas": Decimal("10.01")})


def test_recusa_negativo():
    with pytest.raises(PercentualNegativo):
        aplicar_alteracoes(PERCENTUAIS_PADRAO, {"metas": Decimal(-1)})
