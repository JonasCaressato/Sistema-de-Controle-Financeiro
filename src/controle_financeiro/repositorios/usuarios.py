from sqlalchemy import select
from sqlalchemy.orm import Session

from controle_financeiro.modelos import Usuario


def buscar_por_email(sessao: Session, email: str) -> Usuario | None:
    return sessao.scalar(select(Usuario).where(Usuario.email == email))


def adicionar(sessao: Session, usuario: Usuario) -> None:
    sessao.add(usuario)
    sessao.flush()
