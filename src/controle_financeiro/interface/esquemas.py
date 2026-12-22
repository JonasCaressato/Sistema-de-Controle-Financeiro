from decimal import Decimal
from typing import Annotated, Self

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    StringConstraints,
    model_validator,
)

from controle_financeiro.modelos import Orcamento

Percentual = Annotated[Decimal, Field(ge=0, le=100, decimal_places=2)]


class UsuarioEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    nome: Annotated[
        str, StringConstraints(strip_whitespace=True, min_length=1, max_length=120)
    ]
    email: EmailStr


class UsuarioSaida(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nome: str
    email: str


class OrcamentoAlteracao(BaseModel):
    """Envie só as categorias que deseja mudar."""

    model_config = ConfigDict(
        extra="forbid",
        json_schema_extra={"examples": [{"prazeres": 5, "investimento": 30}]},
    )

    # None significa apenas "não enviado"; um null explícito é recusado.
    gastos_fixos: Percentual = None
    prazeres: Percentual = None
    conforto: Percentual = None
    metas: Percentual = None
    investimento: Percentual = None
    conhecimento: Percentual = None

    @model_validator(mode="after")
    def exigir_alguma_categoria(self) -> Self:
        if not self.model_fields_set:
            raise ValueError("Informe ao menos uma categoria.")
        return self


class OrcamentoSaida(BaseModel):
    percentuais: dict[str, float]
    total: float
    disponivel: float

    @classmethod
    def de_modelo(cls, orcamento: Orcamento) -> Self:
        percentuais = orcamento.percentuais
        total = sum(percentuais.values(), Decimal(0))
        return cls(percentuais=percentuais, total=total, disponivel=100 - total)
