from sqlalchemy.orm import Session

from controle_financeiro.modelos import Orcamento


def buscar(
    sessao: Session, usuario_id: int, *, para_alterar: bool = False
) -> Orcamento | None:
    """Com `para_alterar`, bloqueia a linha até o fim da transação."""
    return sessao.get(Orcamento, usuario_id, with_for_update=para_alterar or None)
