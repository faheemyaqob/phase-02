"""Migration script template."""
from alembic import op
import sqlalchemy as sa

% if context.config.get_section(context.config_ini_section).get('compare_type', False):
# type: ignore
% endif

def upgrade():
    pass


def downgrade():
    pass
