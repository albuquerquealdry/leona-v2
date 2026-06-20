"""Unit tests for SQLFocusSessionRepository and SQLInterruptionRepository."""

import pytest
from unittest.mock import AsyncMock, Mock
from datetime import datetime, timedelta
from uuid import uuid4

from cortex.modules.user_intelligence.domain.entities import FocusSession, Interruption
from cortex.modules.user_intelligence.domain.value_objects import (
    InterruptionType,
    SessionStatus,
    SessionType,
    Severity,
)
from cortex.modules.user_intelligence.infrastructure.persistence.models import (
    FocusSessionSQLAlchemy,
    InterruptionSQLAlchemy,
)
from cortex.modules.user_intelligence.infrastructure.persistence.repositories import (
    SQLFocusSessionRepository,
    SQLInterruptionRepository,
)


@pytest.mark.asyncio
async def test_save_focus_session():
    """Test saving a focus session."""
    mock_session = AsyncMock()
    mock_session.merge = Mock()
    mock_session.flush = AsyncMock()

    repo = SQLFocusSessionRepository(mock_session)

    started = datetime.utcnow()
    session_entity = FocusSession(
        id=str(uuid4()),
        user_id=str(uuid4()),
        task_description="Study",
        session_type=SessionType.LEARNING,
        started_at=started,
        status=SessionStatus.ACTIVE,
    )

    result = await repo.save(session_entity)

    mock_session.merge.assert_called_once()
    mock_session.flush.assert_called_once()


@pytest.mark.asyncio
async def test_find_focus_session_by_id():
    """Test finding a focus session by ID."""
    mock_session = AsyncMock()
    test_id = uuid4()

    session_model = FocusSessionSQLAlchemy(
        id=test_id,
        user_id=uuid4(),
        task_description="Study",
        session_type="learning",
        started_at=datetime.utcnow(),
        status="active",
        created_at=datetime.utcnow(),
    )

    mock_result = Mock()
    mock_result.scalars = Mock(return_value=Mock(first=Mock(return_value=session_model)))
    mock_session.execute = AsyncMock(return_value=mock_result)

    repo = SQLFocusSessionRepository(mock_session)
    found = await repo.find_by_id(str(test_id))

    assert found is not None
    assert found.task_description == "Study"
    assert found.session_type == SessionType.LEARNING


@pytest.mark.asyncio
async def test_find_focus_session_by_id_not_found():
    """Test finding a non-existent session."""
    mock_session = AsyncMock()

    mock_result = Mock()
    mock_result.scalars = Mock(return_value=Mock(first=Mock(return_value=None)))
    mock_session.execute = AsyncMock(return_value=mock_result)

    repo = SQLFocusSessionRepository(mock_session)
    found = await repo.find_by_id(str(uuid4()))

    assert found is None


@pytest.mark.asyncio
async def test_delete_focus_session():
    """Test deleting a focus session."""
    mock_session = AsyncMock()
    test_id = uuid4()

    session_model = Mock()
    mock_result = Mock()
    mock_result.scalars = Mock(return_value=Mock(first=Mock(return_value=session_model)))
    mock_session.execute = AsyncMock(return_value=mock_result)

    repo = SQLFocusSessionRepository(mock_session)
    await repo.delete(str(test_id))

    mock_session.delete.assert_called_once()


@pytest.mark.asyncio
async def test_save_interruption():
    """Test saving an interruption."""
    mock_session = AsyncMock()
    mock_session.add = Mock()
    mock_session.flush = AsyncMock()

    repo = SQLInterruptionRepository(mock_session)

    interruption = Interruption(
        id=str(uuid4()),
        focus_session_id=str(uuid4()),
        type=InterruptionType.PHONE,
        severity=Severity.HIGH,
        description="Instagram",
    )

    result = await repo.save(interruption)

    mock_session.add.assert_called_once()
    mock_session.flush.assert_called_once()


@pytest.mark.asyncio
async def test_find_interruptions_by_session_id():
    """Test finding interruptions by session ID."""
    mock_session = AsyncMock()
    test_session_id = uuid4()

    interruption_model = InterruptionSQLAlchemy(
        id=uuid4(),
        focus_session_id=test_session_id,
        type="phone",
        severity="high",
        description="Instagram",
        created_at=datetime.utcnow(),
    )

    mock_result = Mock()
    mock_result.scalars = Mock(return_value=Mock(all=Mock(return_value=[interruption_model])))
    mock_session.execute = AsyncMock(return_value=mock_result)

    repo = SQLInterruptionRepository(mock_session)
    found = await repo.find_by_session_id(str(test_session_id))

    assert len(found) == 1
    assert found[0].type == InterruptionType.PHONE


@pytest.mark.asyncio
async def test_find_interruptions_by_session_id_empty():
    """Test finding interruptions for session with none."""
    mock_session = AsyncMock()

    mock_result = Mock()
    mock_result.scalars = Mock(return_value=Mock(all=Mock(return_value=[])))
    mock_session.execute = AsyncMock(return_value=mock_result)

    repo = SQLInterruptionRepository(mock_session)
    found = await repo.find_by_session_id(str(uuid4()))

    assert len(found) == 0


@pytest.mark.asyncio
async def test_find_focus_sessions_by_user_id():
    """Test finding focus sessions by user ID."""
    mock_session = AsyncMock()

    session_models = [
        FocusSessionSQLAlchemy(
            id=uuid4(),
            user_id=uuid4(),
            task_description="Study",
            session_type="learning",
            started_at=datetime.utcnow(),
            status="active",
            created_at=datetime.utcnow(),
        ),
    ]

    mock_result = Mock()
    mock_result.scalars = Mock(return_value=Mock(all=Mock(return_value=session_models)))
    mock_session.execute = AsyncMock(return_value=mock_result)

    repo = SQLFocusSessionRepository(mock_session)
    found = await repo.find_by_user_id(str(uuid4()), limit=10)

    assert len(found) == 1
    assert found[0].task_description == "Study"


@pytest.mark.asyncio
async def test_find_latest_focus_session():
    """Test finding latest focus session by user ID."""
    mock_session = AsyncMock()

    session_model = FocusSessionSQLAlchemy(
        id=uuid4(),
        user_id=uuid4(),
        task_description="Latest",
        session_type="deep_work",
        started_at=datetime.utcnow(),
        status="completed",
        duration_minutes=60,
        ended_at=datetime.utcnow(),
        created_at=datetime.utcnow(),
    )

    mock_result = Mock()
    mock_result.scalars = Mock(return_value=Mock(first=Mock(return_value=session_model)))
    mock_session.execute = AsyncMock(return_value=mock_result)

    repo = SQLFocusSessionRepository(mock_session)
    found = await repo.find_latest_by_user_id(str(uuid4()))

    assert found is not None
    assert found.task_description == "Latest"
    assert found.duration_minutes == 60


@pytest.mark.asyncio
async def test_find_completed_sessions_by_user_id():
    """Test finding completed focus sessions."""
    mock_session = AsyncMock()

    session_models = [
        FocusSessionSQLAlchemy(
            id=uuid4(),
            user_id=uuid4(),
            task_description="Completed",
            session_type="deep_work",
            started_at=datetime.utcnow(),
            status="completed",
            duration_minutes=45,
            ended_at=datetime.utcnow(),
            created_at=datetime.utcnow(),
        ),
    ]

    mock_result = Mock()
    mock_result.scalars = Mock(return_value=Mock(all=Mock(return_value=session_models)))
    mock_session.execute = AsyncMock(return_value=mock_result)

    repo = SQLFocusSessionRepository(mock_session)
    found = await repo.find_completed_by_user_id(str(uuid4()))

    assert len(found) == 1


@pytest.mark.asyncio
async def test_delete_interruption():
    """Test deleting an interruption."""
    mock_session = AsyncMock()
    interruption_model = Mock()

    mock_result = Mock()
    mock_result.scalars = Mock(return_value=Mock(first=Mock(return_value=interruption_model)))
    mock_session.execute = AsyncMock(return_value=mock_result)

    repo = SQLInterruptionRepository(mock_session)
    await repo.delete(str(uuid4()))

    mock_session.delete.assert_called_once()