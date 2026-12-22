from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from controle_financeiro.interface.rotas import rotas
from controle_financeiro.servicos.erros import (
    EmailJaCadastrado,
    ErroDeNegocio,
    OrcamentoNaoEncontrado,
)

STATUS_POR_ERRO = {OrcamentoNaoEncontrado: 404, EmailJaCadastrado: 409}

app = FastAPI(title="Sistema de Controle Financeiro", version="0.1.0")
app.include_router(rotas)


@app.exception_handler(ErroDeNegocio)
def tratar_erro_de_negocio(_: Request, erro: ErroDeNegocio) -> JSONResponse:
    return JSONResponse(
        status_code=STATUS_POR_ERRO.get(type(erro), 422), content={"detail": str(erro)}
    )
