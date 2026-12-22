from datetime import datetime

from sqlalchemy import DateTime, Identity, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from controle_financeiro.modelos.base import Base
from controle_financeiro.modelos.orcamento import Orcamento


class Usuario(Base):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(Identity(), primary_key=True)
    nome: Mapped[str] = mapped_column(String(120))
    email: Mapped[str] = mapped_column(String(254), unique=True)
    criado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    orcamento: Mapped[Orcamento] = relationship(cascade="all, delete-orphan")
