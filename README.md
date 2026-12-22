# Sistema de Controle Financeiro

API web em Python (FastAPI) e PostgreSQL para controlar gastos por percentuais teto.

| Categoria | Teto padrão |
| --- | --- |
| Gastos fixos | 35% |
| Prazeres | 10% |
| Conforto | 15% |
| Metas | 10% |
| Investimento | 25% |
| Conhecimento | 5% |

O usuário pode mudar os tetos, desde que a soma nunca passe de 100%. A API valida a
regra e o próprio banco também a garante.

> **Atenção:** ainda não há login. Qualquer pessoa com acesso à API pode ver e alterar
> qualquer orçamento, então use apenas localmente.

## Como rodar

Requer Python 3.11+ e PostgreSQL, com um banco já criado.

```bash
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env         # ajuste a DATABASE_URL
alembic upgrade head
uvicorn controle_financeiro.interface.api:app --reload
```

Documentação interativa: <http://127.0.0.1:8000/docs>

## Rotas

| Método | Rota | Função |
| --- | --- | --- |
| POST | `/usuarios` | Cadastra um usuário com o orçamento padrão |
| GET | `/usuarios/{id}/orcamento` | Mostra os tetos, o total e o que resta |
| PATCH | `/usuarios/{id}/orcamento` | Altera uma ou mais categorias |

## Testes

Os testes de integração **apagam as tabelas** do banco indicado, então use um banco
separado. Sem `TEST_DATABASE_URL`, só os testes unitários rodam.

```bash
TEST_DATABASE_URL=postgresql+psycopg://usuario:senha@localhost:5432/financeiro_teste pytest
```
