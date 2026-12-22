from alembic import context

from controle_financeiro.config.banco import obter_engine
from controle_financeiro.modelos import Base

if context.is_offline_mode():
    context.configure(
        url=obter_engine().url, target_metadata=Base.metadata, literal_binds=True
    )
    with context.begin_transaction():
        context.run_migrations()
else:
    with obter_engine().connect() as conexao:
        context.configure(connection=conexao, target_metadata=Base.metadata)
        with context.begin_transaction():
            context.run_migrations()
