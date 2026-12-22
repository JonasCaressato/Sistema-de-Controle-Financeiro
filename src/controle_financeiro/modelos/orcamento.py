from decimal import Decimal

from sqlalchemy import CheckConstraint, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column

from controle_financeiro.modelos.base import Base

PERCENTUAIS_PADRAO: dict[str, Decimal] = {
    "gastos_fixos": Decimal(35),
    "prazeres": Decimal(10),
    "conforto": Decimal(15),
    "metas": Decimal(10),
    "investimento": Decimal(25),
    "conhecimento": Decimal(5),
}
CATEGORIAS = tuple(PERCENTUAIS_PADRAO)


class Orcamento(Base):
    """Percentuais teto de um usuário.

    As categorias ficam na mesma linha para que um CHECK simples do PostgreSQL
    garanta a soma máxima de 100%, mesmo com alterações simultâneas.
    """

    __tablename__ = "orcamentos"
    __table_args__ = (
        CheckConstraint(" + ".join(CATEGORIAS) + " <= 100", name="ck_orcamentos_soma"),
        CheckConstraint(
            " AND ".join(f"{categoria} >= 0" for categoria in CATEGORIAS),
            name="ck_orcamentos_nao_negativos",
        ),
    )

    usuario_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios.id", ondelete="CASCADE"), primary_key=True
    )
    gastos_fixos: Mapped[Decimal] = mapped_column(Numeric(5, 2))
    prazeres: Mapped[Decimal] = mapped_column(Numeric(5, 2))
    conforto: Mapped[Decimal] = mapped_column(Numeric(5, 2))
    metas: Mapped[Decimal] = mapped_column(Numeric(5, 2))
    investimento: Mapped[Decimal] = mapped_column(Numeric(5, 2))
    conhecimento: Mapped[Decimal] = mapped_column(Numeric(5, 2))

    @property
    def percentuais(self) -> dict[str, Decimal]:
        return {categoria: getattr(self, categoria) for categoria in CATEGORIAS}
