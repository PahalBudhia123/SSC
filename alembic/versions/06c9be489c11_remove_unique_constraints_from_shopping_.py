"""remove unique constraints from shopping_items name

Revision ID: 06c9be489c11
Revises: 7f1dffea3918
Create Date: 2026-03-03 19:22:54.540066

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '06c9be489c11'
down_revision: Union[str, Sequence[str], None] = '7f1dffea3918'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass