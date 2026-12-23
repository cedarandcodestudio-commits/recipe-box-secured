"""Add prep_time to recipes

Revision ID: 5da1c8cd87aa
Revises: 4673c4b79417
Create Date: 2026-12-17 15:06:36.382010

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '5da1c8cd87aa'
down_revision = '4673c4b79417'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('recipes', schema=None) as batch_op:
        batch_op.add_column(sa.Column('prep_time', sa.Integer(), nullable=True))


def downgrade():
    with op.batch_alter_table('recipes', schema=None) as batch_op:
        batch_op.drop_column('prep_time')

    # ### end Alembic commands ###
