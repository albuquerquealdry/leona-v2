"""Unit tests for CalculateFlowScoreUseCase and GetInsightsUseCase."""

import pytest
from unittest.mock import AsyncMock, Mock
from datetime import datetime, timedelta
from uuid import uuid4

from cortex.modules.user_intelligence.application.sprint2_use_cases import (
    CalculateFlowScoreUseCase,
    GetInsightsUseCase,
)
from cortex.modules.user_intelligence.domain.entities import (
    DailyCheckIn,
    FocusSession,
    Interruption,
    User,
)
from cortex.modules.user_intelligence.domain.repositories import (
    BehaviorSignalRepository,
    DailyCheckInRepository,
    FocusSessionRepository,
    InterruptionRepository,
    UserRepository,
)
from cortex.modules.user_intelligence.domain.value_objects import (
    EnergyLevel,
    MoodLevel,
    MotivationLevel,
    SessionStatus,
    SessionType,
    StressLevel,
    InterruptionType,
    Severity,
)


def _make_user():
    return User(
        id="user-id",
        email="test@example.com",
        name="Test",
        timezone="America/Sao_Paulo",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )


def _make_check_in():
    return DailyCheckIn(
        id=str(uuid4()),
        user_id="user-id",
        energy_level=EnergyLevel(8),
        mood_level=MoodLevel(7),
        stress_level=StressLevel(3),
        motivation_level=MotivationLevel(8),
        notes=None,
        created_at=datetime.utcnow(),
    )


def _make_completed_session(duration=45):
    started = datetime.utcnow() - timedelta(minutes=duration)
    session = FocusSession(
        id=str(uuid4()),
        user_id="user-id",
        task_description="Study",
        session_type=SessionType.LEARNING,
        started_at=started,
        status=SessionStatus.COMPLETED,
        ended_at=started + timedelta(minutes=duration),
        duration_minutes=duration,
    )
    return session


@pytest.mark.asyncio
async def test_calculate_flow_score_with_data():
    """Test flow score calculation with check-in and sessions."""
    mock_user_repo = Mock(spec=UserRepository)
    mock_check_in_repo = Mock(spec=DailyCheckInRepository)
    mock_session_repo = Mock(spec=FocusSessionRepository)
    mock_interruption_repo = Mock(spec=InterruptionRepository)
    mock_signal_repo = Mock(spec=BehaviorSignalRepository)

    mock_user_repo.find_by_id = AsyncMock(return_value=_make_user())
    mock_check_in_repo.find_latest_by_user_id = AsyncMock(return_value=_make_check_in())

    sessions = [_make_completed_session(45), _make_completed_session(60)]
    mock_session_repo.find_completed_by_user_id = AsyncMock(return_value=sessions)
    mock_session_repo.find_by_user_id = AsyncMock(return_value=sessions)
    mock_interruption_repo.find_by_session_id = AsyncMock(return_value=[])

    use_case = CalculateFlowScoreUseCase(
        mock_user_repo, mock_check_in_repo, mock_session_repo,
        mock_interruption_repo, mock_signal_repo,
    )

    result = await use_case.execute("user-id")

    assert 0 <= result.flow_score <= 100
    assert isinstance(result.signals, list)


@pytest.mark.asyncio
async def test_calculate_flow_score_no_data():
    """Test flow score calculation with no data."""
    mock_user_repo = Mock(spec=UserRepository)
    mock_check_in_repo = Mock(spec=DailyCheckInRepository)
    mock_session_repo = Mock(spec=FocusSessionRepository)
    mock_interruption_repo = Mock(spec=InterruptionRepository)
    mock_signal_repo = Mock(spec=BehaviorSignalRepository)

    mock_user_repo.find_by_id = AsyncMock(return_value=_make_user())
    mock_check_in_repo.find_latest_by_user_id = AsyncMock(return_value=None)
    mock_session_repo.find_completed_by_user_id = AsyncMock(return_value=[])
    mock_session_repo.find_by_user_id = AsyncMock(return_value=[])
    mock_interruption_repo.find_by_session_id = AsyncMock(return_value=[])

    use_case = CalculateFlowScoreUseCase(
        mock_user_repo, mock_check_in_repo, mock_session_repo,
        mock_interruption_repo, mock_signal_repo,
    )

    result = await use_case.execute("user-id")

    assert 0 <= result.flow_score <= 100


@pytest.mark.asyncio
async def test_calculate_flow_score_user_not_found():
    """Test flow score for non-existent user."""
    mock_user_repo = Mock(spec=UserRepository)
    mock_check_in_repo = Mock(spec=DailyCheckInRepository)
    mock_session_repo = Mock(spec=FocusSessionRepository)
    mock_interruption_repo = Mock(spec=InterruptionRepository)
    mock_signal_repo = Mock(spec=BehaviorSignalRepository)

    mock_user_repo.find_by_id = AsyncMock(return_value=None)

    use_case = CalculateFlowScoreUseCase(
        mock_user_repo, mock_check_in_repo, mock_session_repo,
        mock_interruption_repo, mock_signal_repo,
    )

    from cortex.core.exceptions import ValidationError
    with pytest.raises(ValidationError):
        await use_case.execute("nonexistent")


@pytest.mark.asyncio
async def test_get_insights_with_data():
    """Test insights generation with sessions and interruptions."""
    mock_user_repo = Mock(spec=UserRepository)
    mock_session_repo = Mock(spec=FocusSessionRepository)
    mock_interruption_repo = Mock(spec=InterruptionRepository)

    mock_user_repo.find_by_id = AsyncMock(return_value=_make_user())

    sessions = [_make_completed_session(45), _make_completed_session(60)]
    mock_session_repo.find_completed_by_user_id = AsyncMock(return_value=sessions)
    mock_session_repo.find_by_user_id = AsyncMock(return_value=sessions)

    interruption = Interruption(
        id=str(uuid4()),
        focus_session_id=sessions[0].id,
        type=InterruptionType.PHONE,
        severity=Severity.HIGH,
        description="Instagram",
    )
    mock_interruption_repo.find_by_session_id = AsyncMock(return_value=[interruption])

    use_case = GetInsightsUseCase(mock_user_repo, mock_session_repo, mock_interruption_repo)

    result = await use_case.execute("user-id")

    assert isinstance(result.best_focus_hours, list)
    assert result.average_session_duration > 0
    assert isinstance(result.top_interruptions, list)
    assert 0 <= result.consistency_score <= 100


@pytest.mark.asyncio
async def test_get_insights_no_data():
    """Test insights generation with no sessions."""
    mock_user_repo = Mock(spec=UserRepository)
    mock_session_repo = Mock(spec=FocusSessionRepository)
    mock_interruption_repo = Mock(spec=InterruptionRepository)

    mock_user_repo.find_by_id = AsyncMock(return_value=_make_user())
    mock_session_repo.find_completed_by_user_id = AsyncMock(return_value=[])
    mock_session_repo.find_by_user_id = AsyncMock(return_value=[])
    mock_interruption_repo.find_by_session_id = AsyncMock(return_value=[])

    use_case = GetInsightsUseCase(mock_user_repo, mock_session_repo, mock_interruption_repo)

    result = await use_case.execute("user-id")

    assert result.best_focus_hours == []
    assert result.average_session_duration == 0
    assert result.top_interruptions == []
    assert result.consistency_score == 0


@pytest.mark.asyncio
async def test_get_insights_user_not_found():
    """Test insights for non-existent user."""
    mock_user_repo = Mock(spec=UserRepository)
    mock_session_repo = Mock(spec=FocusSessionRepository)
    mock_interruption_repo = Mock(spec=InterruptionRepository)

    mock_user_repo.find_by_id = AsyncMock(return_value=None)

    use_case = GetInsightsUseCase(mock_user_repo, mock_session_repo, mock_interruption_repo)

    from cortex.core.exceptions import ValidationError
    with pytest.raises(ValidationError):
        await use_case.execute("nonexistent")