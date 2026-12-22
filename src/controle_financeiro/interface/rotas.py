from typing import Annotated

from fastapi import APIRouter, Depends, Path, status
from sqlalchemy.orm import Session

from controle_financeiro.config.banco import obter_sessao
from controle_financeiro.interface.esquemas import (
    OrcamentoAlteracao,
    OrcamentoSaida,
    UsuarioEntrada,
    UsuarioSaida,
)
from controle_financeiro.modelos import Usuario
from controle_financeiro.servicos import orcamentos, usuarios

Sessao = Annotated[Session, Depends(obter_sessao)]
UsuarioId = Annotated[int, Path(ge=1, le=2**31 - 1)]

rotas = APIRouter(prefix="/usuarios")


@rotas.post(
    "",
    status_code=status.HTTP_201_CREATED,
    response_model=UsuarioSaida,
    tags=["usuários"],
)
def cadastrar_usuario(dados: UsuarioEntrada, sessao: Sessao) -> Usuario:
    return usuarios.cadastrar(sessao, dados.nome, dados.email)


@rotas.get("/{usuario_id}/orcamento", tags=["orçamento"])
def consultar_orcamento(usuario_id: UsuarioId, sessao: Sessao) -> OrcamentoSaida:
    return OrcamentoSaida.de_modelo(orcamentos.consultar(sessao, usuario_id))


@rotas.patch("/{usuario_id}/orcamento", tags=["orçamento"])
def alterar_orcamento(
    usuario_id: UsuarioId, dados: OrcamentoAlteracao, sessao: Sessao
) -> OrcamentoSaida:
    alteracoes = dados.model_dump(exclude_unset=True)
    return OrcamentoSaida.de_modelo(orcamentos.alterar(sessao, usuario_id, alteracoes))
