from collections.abc import Mapping
from decimal import Decimal

from sqlalchemy.orm import Session

from controle_financeiro.modelos import Orcamento
from controle_financeiro.repositorios import orcamentos as repositorio
from controle_financeiro.servicos.erros import (
    OrcamentoNaoEncontrado,
    PercentualNegativo,
    SomaAcimaDoLimite,
)

LIMITE = Decimal(100)


def aplicar_alteracoes(
    atuais: Mapping[str, Decimal], alteracoes: Mapping[str, Decimal]
) -> dict[str, Decimal]:
    """Devolve os percentuais resultantes, validando o conjunto final."""
    novos = {**atuais, **alteracoes}
    for categoria, percentual in novos.items():
        if percentual < 0:
            raise PercentualNegativo(categoria)
    soma = sum(novos.values(), Decimal(0))
    if soma > LIMITE:
        raise SomaAcimaDoLimite(soma)
    return novos


def consultar(sessao: Session, usuario_id: int) -> Orcamento:
    orcamento = repositorio.buscar(sessao, usuario_id)
    if orcamento is None:
        raise OrcamentoNaoEncontrado
    return orcamento


def alterar(
    sessao: Session, usuario_id: int, alteracoes: Mapping[str, Decimal]
) -> Orcamento:
    orcamento = repositorio.buscar(sessao, usuario_id, para_alterar=True)
    if orcamento is None:
        raise OrcamentoNaoEncontrado
    novos = aplicar_alteracoes(orcamento.percentuais, alteracoes)
    for categoria, percentual in novos.items():
        setattr(orcamento, categoria, percentual)
    sessao.commit()
    return orcamento
