from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from controle_financeiro.modelos import PERCENTUAIS_PADRAO, Orcamento, Usuario
from controle_financeiro.repositorios import usuarios as repositorio
from controle_financeiro.servicos.erros import EmailJaCadastrado


def cadastrar(sessao: Session, nome: str, email: str) -> Usuario:
    """Cria o usuário já com o orçamento padrão."""
    email = email.lower()
    if repositorio.buscar_por_email(sessao, email):
        raise EmailJaCadastrado
    usuario = Usuario(nome=nome, email=email, orcamento=Orcamento(**PERCENTUAIS_PADRAO))
    try:
        repositorio.adicionar(sessao, usuario)
    except IntegrityError as erro:
        sessao.rollback()
        # Outro cadastro com o mesmo e-mail terminou entre a busca e a gravação.
        if repositorio.buscar_por_email(sessao, email):
            raise EmailJaCadastrado from erro
        raise
    sessao.commit()
    return usuario
