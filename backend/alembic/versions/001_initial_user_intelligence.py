"""Initial migration for user intelligence

Revision ID: 001_initial
Revises:
Create Date: 2024-06-16 08:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = '001_initial'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'users',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('email', sa.String(255), nullable=False, unique=True),
        sa.Column('name', sa.String(255), nullable=False),
        sa.Column('timezone', sa.String(100), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.func.now()),
        sa.Column('updated_at', sa.DateTime(), nullable=False, server_default=sa.func.now()),
        sa.Column('status', sa.Enum('active', 'inactive', 'suspended', name='user_status'), nullable=False, server_default='active'),
    )
    op.create_index(op.f('ix_users_email'), 'users', ['email'])
    op.create_index(op.f('ix_users_id'), 'users', ['id'])

    op.create_table(
        'user_profiles',
        sa.Column('user_id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('occupation', sa.String(255), nullable=True),
        sa.Column('age_range', sa.String(50), nullable=True),
        sa.Column('goals_summary', sa.String(1000), nullable=True),
        sa.Column('experience_level', sa.String(100), nullable=True),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
    )

    op.create_table(
        'user_preferences',
        sa.Column('user_id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('coaching_style', sa.Enum('supportive', 'challenging', 'balanced', name='coaching_style'), nullable=False, server_default='balanced'),
        sa.Column('notification_frequency', sa.Enum('immediate', 'hourly', 'daily', 'weekly', name='notification_frequency'), nullable=False, server_default='daily'),
        sa.Column('work_schedule', sa.Enum('morning', 'afternoon', 'evening', 'flexible', name='work_schedule'), nullable=False, server_default='flexible'),
        sa.Column('preferred_focus_duration', sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
    )

    op.create_table(
        'daily_checkins',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('energy_level', sa.Integer(), nullable=False),
        sa.Column('mood_level', sa.Integer(), nullable=False),
        sa.Column('stress_level', sa.Integer(), nullable=False),
        sa.Column('motivation_level', sa.Integer(), nullable=False),
        sa.Column('notes', sa.String(1000), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.func.now()),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
    )
    op.create_index(op.f('ix_daily_checkins_created_at'), 'daily_checkins', ['created_at'])
    op.create_index(op.f('ix_daily_checkins_id'), 'daily_checkins', ['id'])
    op.create_index(op.f('ix_daily_checkins_user_id'), 'daily_checkins', ['user_id'])


def downgrade() -> None:
    op.drop_index(op.f('ix_daily_checkins_user_id'), table_name='daily_checkins')
    op.drop_index(op.f('ix_daily_checkins_id'), table_name='daily_checkins')
    op.drop_index(op.f('ix_daily_checkins_created_at'), table_name='daily_checkins')
    op.drop_table('daily_checkins')

    op.drop_table('user_preferences')

    op.drop_table('user_profiles')

    op.drop_index(op.f('ix_users_id'), table_name='users')
    op.drop_index(op.f('ix_users_email'), table_name='users')
    op.drop_table('users')