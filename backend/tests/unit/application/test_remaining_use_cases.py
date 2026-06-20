"""Unit tests for remaining Sprint 1 use cases."""

import pytest
from unittest.mock import AsyncMock, Mock
from datetime import datetime
from uuid import uuid4

from cortex.modules.user_intelligence.application.dto import (
    CreateCheckInDTO,
    UpdatePreferencesDTO,
)
from cortex.modules.user_intelligence.application.use_cases import (
    CreateCheckInUseCase,
    UpdatePreferencesUseCase,
)
from cortex.modules.user_intelligence.domain.entities import (
    User,
    UserPreferences,
)
from cortex.modules.user_intelligence.domain.repositories import (
    DailyCheckInRepository,
    UserPreferencesRepository,
    UserRepository,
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


@pytest.mark.asyncio
async def test_update_preferences_new():
    """Test updating preferences (new)."""
    mock_user_repo = Mock(spec=UserRepository)
    mock_prefs_repo = Mock(spec=UserPreferencesRepository)

    mock_user_repo.find_by_id = AsyncMock(return_value=_make_user())
    mock_prefs_repo.find_by_user_id = AsyncMock(return_value=None)

    saved_prefs = UserPreferences(
        user_id="user-id",
        coaching_style="supportive",
        notification_frequency="immediate",
        work_schedule="morning",
        preferred_focus_duration=25,
    )
    mock_prefs_repo.save = AsyncMock(return_value=saved_prefs)

    use_case = UpdatePreferencesUseCase(mock_user_repo, mock_prefs_repo)
    dto = UpdatePreferencesDTO(
        user_id="user-id",
        coaching_style="supportive",
        notification_frequency="immediate",
        work_schedule="morning",
        preferred_focus_duration=25,
    )

    result = await use_case.execute(dto)

    assert result.coaching_style == "supportive"
    assert result.preferred_focus_duration == 25


@pytest.mark.asyncio
async def test_update_preferences_existing():
    """Test updating existing preferences."""
    mock_user_repo = Mock(spec=UserRepository)
    mock_prefs_repo = Mock(spec=UserPreferencesRepository)

    existing_prefs = UserPreferences(
        user_id="user-id",
        coaching_style="balanced",
    )

    mock_user_repo.find_by_id = AsyncMock(return_value=_make_user())
    mock_prefs_repo.find_by_user_id = AsyncMock(return_value=existing_prefs)
    mock_prefs_repo.save = AsyncMock(return_value=existing_prefs)

    use_case = UpdatePreferencesUseCase(mock_user_repo, mock_prefs_repo)
    dto = UpdatePreferencesDTO(
        user_id="user-id",
        coaching_style="challenging",
    )

    result = await use_case.execute(dto)

    assert result.coaching_style == "challenging"


@pytest.mark.asyncio
async def test_create_check_in_success():
    """Test successful check-in creation."""
    mock_user_repo = Mock(spec=UserRepository)
    mock_check_in_repo = Mock(spec=DailyCheckInRepository)

    mock_user_repo.find_by_id = AsyncMock(return_value=_make_user())

    async def mock_save(check_in):
        return check_in
    mock_check_in_repo.save = AsyncMock(side_effect=mock_save)

    use_case = CreateCheckInUseCase(mock_user_repo, mock_check_in_repo)
    dto = CreateCheckInDTO(
        user_id="user-id",
        energy_level=8,
        mood_level=7,
        stress_level=3,
        motivation_level=9,
    )

    result = await use_case.execute(dto)

    assert result.energy_level == 8
    assert result.mood_level == 7
    assert result.stress_level == 3
    assert result.motivation_level == 9


@pytest.mark.asyncio
async def test_create_check_in_user_not_found():
    """Test check-in for non-existent user."""
    mock_user_repo = Mock(spec=UserRepository)
    mock_check_in_repo = Mock(spec=DailyCheckInRepository)

    mock_user_repo.find_by_id = AsyncMock(return_value=None)

    use_case = CreateCheckInUseCase(mock_user_repo, mock_check_in_repo)
    dto = CreateCheckInDTO(
        user_id="nonexistent",
        energy_level=5,
        mood_level=5,
        stress_level=5,
        motivation_level=5,
    )

    from cortex.core.exceptions import ValidationError
    with pytest.raises(ValidationError):
        await use_case.execute(dto)