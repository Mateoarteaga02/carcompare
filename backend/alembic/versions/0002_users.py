"""add users

Revision ID: 0002_users
Revises: 0001_initial
Create Date: 2025-12-12 00:10:00.000000

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '0002_users'
down_revision = '0001_initial'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'users',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('username', sa.String(), unique=True, nullable=False),
        sa.Column('api_key', sa.String(), unique=True, nullable=False),
    )


def downgrade():
    op.drop_table('users')
