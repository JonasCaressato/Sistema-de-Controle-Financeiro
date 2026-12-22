from decimal import Decimal


class ErroDeNegocio(Exception):
    """Regra de negócio violada; a mensagem pode ser mostrada ao usuário."""


class OrcamentoNaoEncontrado(ErroDeNegocio):
    def __init__(self) -> None:
        super().__init__("Usuário não encontrado.")


class EmailJaCadastrado(ErroDeNegocio):
    def __init__(self) -> None:
        super().__init__("Este e-mail já está cadastrado.")


class PercentualNegativo(ErroDeNegocio):
    def __init__(self, categoria: str) -> None:
        super().__init__(f"O percentual de {categoria} não pode ser negativo.")


class SomaAcimaDoLimite(ErroDeNegocio):
    def __init__(self, soma: Decimal) -> None:
        super().__init__(
            f"A soma dos percentuais seria {soma:.2f}%, acima do limite de 100%. "
            "Reduza outra categoria."
        )
