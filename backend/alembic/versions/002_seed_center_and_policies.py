"""Seed center and policies

Revision ID: 002
Revises: 001
Create Date: 2024-01-01 00:01:00

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = '002'
down_revision: Union[str, None] = '001'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    conn = op.get_bind()
    try:
        conn.execute(sa.text("INSERT INTO centers (name, slug) VALUES ('EduNation Academy', 'edunation')"))
    except Exception:
        pass
    try:
        conn.execute(sa.text("""
            INSERT INTO teacher_policies (key, value, description) VALUES
            ('teacher_daily_same_reason_limit', '1', 'Max awards per student per reason per day')
        """))
    except Exception:
        pass


def downgrade() -> None:
    conn = op.get_bind()
    conn.execute(sa.text("DELETE FROM teacher_policies WHERE key = 'teacher_daily_same_reason_limit'"))
    conn.execute(sa.text("DELETE FROM centers WHERE slug = 'edunation'"))
