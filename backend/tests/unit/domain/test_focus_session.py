"""Unit tests for FocusSession and Interruption entities."""

import pytest
from datetime import datetime, timedelta

from cortex.core.exceptions import ValidationError
from cortex.modules.user_intelligence.domain.entities import FocusSession, Interruption
from cortex.modules.user_intelligence.domain.value_objects import (
    InterruptionType,
    SessionStatus,
    SessionType,
    Severity,
)


def test_focus_session_creation():
    """Test focus session creation with valid data."""
    session = FocusSession(
        id="test-id",
        user_id="user-id",
        task_description="Study Kubernetes",
        session_type=SessionType.LEARNING,
        started_at=datetime.utcnow(),
    )

    assert session.id == "test-id"
    assert session.session_type == SessionType.LEARNING
    assert session.status == SessionStatus.ACTIVE
    assert session.duration_minutes is None
    assert session.ended_at is None


def test_focus_session_validate_empty_description():
    """Test validation with empty task description."""
    session = FocusSession(
        id="test-id",
        user_id="user-id",
        task_description="",
        session_type=SessionType.DEEP_WORK,
        started_at=datetime.utcnow(),
    )

    with pytest.raises(ValidationError):
        session.validate()


def test_focus_session_finish():
    """Test finishing a focus session."""
    started = datetime.utcnow()
    session = FocusSession(
        id="test-id",
        user_id="user-id",
        task_description="Study",
        session_type=SessionType.LEARNING,
        started_at=started,
    )

    ended = started + timedelta(minutes=45)
    session.finish(ended)

    assert session.status == SessionStatus.COMPLETED
    assert session.ended_at == ended
    assert session.duration_minutes == 45
    assert session.is_completed is True


def test_focus_session_finish_already_completed():
    """Test finishing an already completed session."""
    started = datetime.utcnow()
    session = FocusSession(
        id="test-id",
        user_id="user-id",
        task_description="Study",
        session_type=SessionType.LEARNING,
        started_at=started,
    )

    ended = started + timedelta(minutes=30)
    session.finish(ended)

    with pytest.raises(ValidationError):
        session.finish(ended)


def test_focus_session_finish_before_start():
    """Test finishing with ended_at before started_at."""
    started = datetime.utcnow()
    session = FocusSession(
        id="test-id",
        user_id="user-id",
        task_description="Study",
        session_type=SessionType.LEARNING,
        started_at=started,
    )

    with pytest.raises(ValidationError):
        session.finish(started - timedelta(minutes=5))


def test_interruption_creation():
    """Test interruption creation."""
    interruption = Interruption(
        id="test-id",
        focus_session_id="session-id",
        type=InterruptionType.PHONE,
        severity=Severity.HIGH,
        description="Instagram",
    )

    assert interruption.type == InterruptionType.PHONE
    assert interruption.severity == Severity.HIGH


def test_interruption_validate():
    """Test interruption validation."""
    interruption = Interruption(
        id="test-id",
        focus_session_id="session-id",
        type=InterruptionType.SOCIAL_MEDIA,
        severity=Severity.MEDIUM,
    )
    interruption.validate()