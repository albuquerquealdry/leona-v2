"""Sprint 2 migration for flow and behavior intelligence

Revision ID: 002_sprint2
Revises: 001_initial
Create Date: 2024-06-20 10:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = '002_sprint2'
down_revision: Union[str, None] = '001_initial'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'focus_sessions',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), sa.ForeignKey('users.id'), nullable=False),
        sa.Column('task_description', sa.String(1000), nullable=False),
        sa.Column(
            'session_type',
            sa.Enum('deep_work', 'learning', 'planning', 'execution', 'meeting', name='session_type'),
            nullable=False,
        ),
        sa.Column('started_at', sa.DateTime(), nullable=False),
        sa.Column(
            'status',
            sa.Enum('active', 'completed', name='session_status'),
            nullable=False,
            server_default='active',
        ),
        sa.Column('ended_at', sa.DateTime(), nullable=True),
        sa.Column('duration_minutes', sa.Integer(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.func.now()),
    )
    op.create_index(op.f('ix_focus_sessions_user_id'), 'focus_sessions', ['user_id'])
    op.create_index(op.f('ix_focus_sessions_created_at'), 'focus_sessions', ['created_at'])

    op.create_table(
        'interruptions',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column(
            'focus_session_id',
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey('focus_sessions.id'),
            nullable=False,
        ),
        sa.Column(
            'type',
            sa.Enum('phone', 'social_media', 'meeting', 'fatigue', 'external', 'unknown', name='interruption_type'),
            nullable=False,
        ),
        sa.Column(
            'severity',
            sa.Enum('low', 'medium', 'high', name='severity'),
            nullable=False,
        ),
        sa.Column('description', sa.String(1000), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.func.now()),
    )
    op.create_index(op.f('ix_interruptions_focus_session_id'), 'interruptions', ['focus_session_id'])
    op.create_index(op.f('ix_interruptions_created_at'), 'interruptions', ['created_at'])

    op.create_table(
        'behavior_signals',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), sa.ForeignKey('users.id'), nullable=False),
        sa.Column(
            'signal_type',
            sa.Enum(
                'high_energy', 'low_energy', 'procrastination_risk', 'flow_tendency',
                'fatigue_risk', 'consistency', name='signal_type',
            ),
            nullable=False,
        ),
        sa.Column('score', sa.Integer(), nullable=False),
        sa.Column('metadata_json', sa.String(2000), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.func.now()),
    )
    op.create_index(op.f('ix_behavior_signals_user_id'), 'behavior_signals', ['user_id'])
    op.create_index(op.f('ix_behavior_signals_created_at'), 'behavior_signals', ['created_at'])


def downgrade() -> None:
    op.drop_index(op.f('ix_behavior_signals_created_at'), table_name='behavior_signals')
    op.drop_index(op.f('ix_behavior_signals_user_id'), table_name='behavior_signals')
    op.drop_table('behavior_signals')

    op.drop_index(op.f('ix_interruptions_created_at'), table_name='interruptions')
    op.drop_index(op.f('ix_interruptions_focus_session_id'), table_name='interruptions')
    op.drop_table('interruptions')

    op.drop_index(op.f('ix_focus_sessions_created_at'), table_name='focus_sessions')
    op.drop_index(op.f('ix_focus_sessions_user_id'), table_name='focus_sessions')
    op.drop_table('focus_sessions')