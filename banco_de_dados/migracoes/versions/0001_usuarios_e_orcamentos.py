"""Cria usuarios e orcamentos."""

import sqlalchemy as sa
from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "usuarios",
        sa.Column("id", sa.Integer(), sa.Identity(), primary_key=True),
        sa.Column("nome", sa.String(120), nullable=False),
        sa.Column("email", sa.String(254), nullable=False, unique=True),
        sa.Column(
            "criado_em",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
    )
    op.create_table(
        "orcamentos",
        sa.Column(
            "usuario_id",
            sa.Integer(),
            sa.ForeignKey("usuarios.id", ondelete="CASCADE"),
            primary_key=True,
        ),
        sa.Column("gastos_fixos", sa.Numeric(5, 2), nullable=False),
        sa.Column("prazeres", sa.Numeric(5, 2), nullable=False),
        sa.Column("conforto", sa.Numeric(5, 2), nullable=False),
        sa.Column("metas", sa.Numeric(5, 2), nullable=False),
        sa.Column("investimento", sa.Numeric(5, 2), nullable=False),
        sa.Column("conhecimento", sa.Numeric(5, 2), nullable=False),
        sa.CheckConstraint(
            "gastos_fixos + prazeres + conforto + metas + investimento"
            " + conhecimento <= 100",
            name="ck_orcamentos_soma",
        ),
        sa.CheckConstraint(
            "gastos_fixos >= 0 AND prazeres >= 0 AND conforto >= 0 AND metas >= 0"
            " AND investimento >= 0 AND conhecimento >= 0",
            name="ck_orcamentos_nao_negativos",
        ),
    )


def downgrade() -> None:
    op.drop_table("orcamentos")
    op.drop_table("usuarios")
