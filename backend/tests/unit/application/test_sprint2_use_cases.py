"""Unit tests for Sprint 2 use cases."""

import pytest
from unittest.mock import AsyncMock, Mock
from datetime import datetime, timedelta
from uuid import uuid4

from cortex.core.exceptions import ValidationError
from cortex.modules.user_intelligence.application.dto import (
    EndFocusSessionDTO,
    RegisterInterruptionDTO,
    StartFocusSessionDTO,
)
from cortex.modules.user_intelligence.application.sprint2_use_cases import (
    StartFocusSessionUseCase,
    EndFocusSessionUseCase,
    RegisterInterruptionUseCase,
)
from cortex.modules.user_intelligence.domain.entities import FocusSession, User
from cortex.modules.user_intelligence.domain.repositories import (
    FocusSessionRepository,
    InterruptionRepository,
    UserRepository,
)
from cortex.modules.user_intelligence.domain.value_objects import (
    SessionStatus,
    SessionType,
    InterruptionType,
    Severity,
)


@pytest.mark.asyncio
async def test_start_focus_session_success():
    """Test successful focus session start."""
    mock_user_repo = Mock(spec=UserRepository)
    mock_session_repo = Mock(spec=FocusSessionRepository)

    user = User(
        id="user-id",
        email="test@example.com",
        name="Test",
        timezone="America/Sao_Paulo",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )

    mock_user_repo.find_by_id = AsyncMock(return_value=user)

    async def mock_save(session_entity):
        return session_entity
    mock_session_repo.save = AsyncMock(side_effect=mock_save)

    use_case = StartFocusSessionUseCase(mock_user_repo, mock_session_repo)
    dto = StartFocusSessionDTO(
        user_id="user-id",
        task_description="Study Kubernetes",
        session_type="learning",
    )

    result = await use_case.execute(dto)

    assert result.user_id == "user-id"
    assert result.task_description == "Study Kubernetes"
    assert result.session_type == "learning"
    assert result.status == "active"


@pytest.mark.asyncio
async def test_start_focus_session_user_not_found():
    """Test starting session for non-existent user."""
    mock_user_repo = Mock(spec=UserRepository)
    mock_session_repo = Mock(spec=FocusSessionRepository)

    mock_user_repo.find_by_id = AsyncMock(return_value=None)

    use_case = StartFocusSessionUseCase(mock_user_repo, mock_session_repo)
    dto = StartFocusSessionDTO(
        user_id="nonexistent",
        task_description="Study",
        session_type="learning",
    )

    with pytest.raises(ValidationError):
        await use_case.execute(dto)


@pytest.mark.asyncio
async def test_end_focus_session_success():
    """Test successful focus session end."""
    mock_session_repo = Mock(spec=FocusSessionRepository)

    started = datetime.utcnow()
    session = FocusSession(
        id="session-id",
        user_id="user-id",
        task_description="Study",
        session_type=SessionType.LEARNING,
        started_at=started,
    )

    mock_session_repo.find_by_id = AsyncMock(return_value=session)

    async def mock_save(session_entity):
        return session_entity
    mock_session_repo.save = AsyncMock(side_effect=mock_save)

    use_case = EndFocusSessionUseCase(mock_session_repo)
    dto = EndFocusSessionDTO(
        session_id="session-id",
        ended_at=started + timedelta(minutes=30),
    )

    result = await use_case.execute(dto)

    assert result.status == "completed"
    assert result.duration_minutes == 30


@pytest.mark.asyncio
async def test_end_focus_session_not_found():
    """Test ending non-existent session."""
    mock_session_repo = Mock(spec=FocusSessionRepository)
    mock_session_repo.find_by_id = AsyncMock(return_value=None)

    use_case = EndFocusSessionUseCase(mock_session_repo)
    dto = EndFocusSessionDTO(session_id="nonexistent")

    with pytest.raises(ValidationError):
        await use_case.execute(dto)


@pytest.mark.asyncio
async def test_register_interruption_success():
    """Test successful interruption registration."""
    mock_session_repo = Mock(spec=FocusSessionRepository)
    mock_interruption_repo = Mock(spec=InterruptionRepository)

    started = datetime.utcnow()
    session = FocusSession(
        id="session-id",
        user_id="user-id",
        task_description="Study",
        session_type=SessionType.LEARNING,
        started_at=started,
    )

    mock_session_repo.find_by_id = AsyncMock(return_value=session)

    async def mock_save(interruption_entity):
        return interruption_entity
    mock_interruption_repo.save = AsyncMock(side_effect=mock_save)

    use_case = RegisterInterruptionUseCase(mock_session_repo, mock_interruption_repo)
    dto = RegisterInterruptionDTO(
        focus_session_id="session-id",
        type="phone",
        severity="high",
        description="Instagram",
    )

    result = await use_case.execute(dto)

    assert result.type == "phone"
    assert result.severity == "high"
    assert result.description == "Instagram"


@pytest.mark.asyncio
async def test_register_interruption_session_not_found():
    """Test registering interruption for non-existent session."""
    mock_session_repo = Mock(spec=FocusSessionRepository)
    mock_interruption_repo = Mock(spec=InterruptionRepository)

    mock_session_repo.find_by_id = AsyncMock(return_value=None)

    use_case = RegisterInterruptionUseCase(mock_session_repo, mock_interruption_repo)
    dto = RegisterInterruptionDTO(
        focus_session_id="nonexistent",
        type="phone",
        severity="high",
    )

    with pytest.raises(ValidationError):
        await use_case.execute(dto)