"""Unit tests for GetUserContextUseCase."""

import pytest
from unittest.mock import AsyncMock, Mock
from datetime import datetime
from uuid import uuid4

from cortex.modules.user_intelligence.application.use_cases import GetUserContextUseCase
from cortex.modules.user_intelligence.domain.entities import (
    DailyCheckIn,
    User,
    UserProfile,
    UserPreferences,
)
from cortex.modules.user_intelligence.domain.repositories import (
    DailyCheckInRepository,
    UserProfileRepository,
    UserPreferencesRepository,
    UserRepository,
)
from cortex.modules.user_intelligence.domain.value_objects import (
    EnergyLevel,
    MoodLevel,
    MotivationLevel,
    StressLevel,
)


@pytest.mark.asyncio
async def test_get_user_context_full():
    """Test getting user context with all data."""
    mock_user_repo = Mock(spec=UserRepository)
    mock_profile_repo = Mock(spec=UserProfileRepository)
    mock_prefs_repo = Mock(spec=UserPreferencesRepository)
    mock_check_in_repo = Mock(spec=DailyCheckInRepository)

    user = User(
        id="user-id",
        email="test@example.com",
        name="Test",
        timezone="America/Sao_Paulo",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )
    profile = UserProfile(user_id="user-id", occupation="Engineer")
    prefs = UserPreferences(user_id="user-id", coaching_style="balanced")
    check_in = DailyCheckIn(
        id=str(uuid4()),
        user_id="user-id",
        energy_level=EnergyLevel(8),
        mood_level=MoodLevel(7),
        stress_level=StressLevel(3),
        motivation_level=MotivationLevel(9),
    )

    mock_user_repo.find_by_id = AsyncMock(return_value=user)
    mock_profile_repo.find_by_user_id = AsyncMock(return_value=profile)
    mock_prefs_repo.find_by_user_id = AsyncMock(return_value=prefs)
    mock_check_in_repo.find_latest_by_user_id = AsyncMock(return_value=check_in)

    use_case = GetUserContextUseCase(
        mock_user_repo, mock_profile_repo, mock_prefs_repo, mock_check_in_repo
    )

    result = await use_case.execute("user-id")

    assert result.user is not None
    assert result.user.email == "test@example.com"
    assert result.profile is not None
    assert result.profile.occupation == "Engineer"
    assert result.preferences is not None
    assert result.latest_checkin is not None
    assert result.latest_checkin.energy_level == 8


@pytest.mark.asyncio
async def test_get_user_context_empty():
    """Test getting user context with no data."""
    mock_user_repo = Mock(spec=UserRepository)
    mock_profile_repo = Mock(spec=UserProfileRepository)
    mock_prefs_repo = Mock(spec=UserPreferencesRepository)
    mock_check_in_repo = Mock(spec=DailyCheckInRepository)

    mock_user_repo.find_by_id = AsyncMock(return_value=None)
    mock_profile_repo.find_by_user_id = AsyncMock(return_value=None)
    mock_prefs_repo.find_by_user_id = AsyncMock(return_value=None)
    mock_check_in_repo.find_latest_by_user_id = AsyncMock(return_value=None)

    use_case = GetUserContextUseCase(
        mock_user_repo, mock_profile_repo, mock_prefs_repo, mock_check_in_repo
    )

    result = await use_case.execute("user-id")

    assert result.user is None
    assert result.profile is None
    assert result.preferences is None
    assert result.latest_checkin is None