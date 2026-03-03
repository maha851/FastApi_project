"""add_rooms

Revision ID: c5d529a9bf72
Revises: a9f576d8e12d
Create Date: 2026-02-14 17:31:48.689692

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "c5d529a9bf72"
down_revision: Union[str, Sequence[str], None] = "d86608376ff0"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "rooms",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("hotel_id", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(), nullable=False),
        sa.Column("description", sa.String(), nullable=True),
        sa.Column("price", sa.Integer(), nullable=False),
        sa.Column("quantity", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(
            ["hotel_id"],
            ["hotels.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
    )


def downgrade() -> None:
    op.drop_table("rooms")