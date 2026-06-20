"""Unit tests for UpdateProfileUseCase."""

import pytest
from unittest.mock import AsyncMock, Mock
from datetime import datetime
from uuid import uuid4

from cortex.modules.user_intelligence.application.dto import UpdateProfileDTO, UserProfileResponseDTO
from cortex.modules.user_intelligence.application.use_cases import UpdateProfileUseCase
from cortex.modules.user_intelligence.domain.entities import User, UserProfile
from cortex.modules.user_intelligence.domain.repositories import UserRepository, UserProfileRepository


@pytest.mark.asyncio
async def test_update_profile_new():
    """Test updating profile for a user (new profile)."""
    mock_user_repo = Mock(spec=UserRepository)
    mock_profile_repo = Mock(spec=UserProfileRepository)
    
    user = User(
        id="test-id",
        email="test@example.com",
        name="Test User",
        timezone="America/Sao_Paulo",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )
    
    saved_profile = UserProfile(
        user_id="test-id",
        occupation="Engineer",
        age_range="25-34",
        goals_summary="Build a startup",
        experience_level="Senior",
    )
    
    mock_user_repo.find_by_id = AsyncMock(return_value=user)
    mock_profile_repo.find_by_user_id = AsyncMock(return_value=None)
    mock_profile_repo.save = AsyncMock(return_value=saved_profile)
    
    use_case = UpdateProfileUseCase(mock_user_repo, mock_profile_repo)
    dto = UpdateProfileDTO(
        user_id="test-id",
        occupation="Engineer",
    )
    
    result = await use_case.execute(dto)
    
    assert result is not None
    assert result.occupation == "Engineer"
    mock_user_repo.find_by_id.assert_called_once_with("test-id")
    mock_profile_repo.save.assert_called_once()