"""Unit tests for SQLUserProfileRepository."""

import pytest
from unittest.mock import AsyncMock, Mock
from datetime import datetime
from uuid import uuid4

from cortex.modules.user_intelligence.domain.entities import UserProfile
from cortex.modules.user_intelligence.infrastructure.persistence.repositories import SQLUserProfileRepository
from cortex.modules.user_intelligence.infrastructure.persistence.models import UserProfileSQLAlchemy


@pytest.mark.asyncio
async def test_save_profile():
    """Test saving a user profile."""
    mock_session = AsyncMock()
    mock_session.merge = Mock()
    mock_session.flush = AsyncMock()
    
    repo = SQLUserProfileRepository(mock_session)
    
    profile = UserProfile(
        user_id=str(uuid4()),
        occupation="Engineer",
        age_range="25-34",
        goals_summary="Build a startup",
        experience_level="Senior",
    )
    
    saved_profile = await repo.save(profile)
    
    assert saved_profile.occupation == "Engineer"
    mock_session.merge.assert_called_once()
    mock_session.flush.assert_called_once()


@pytest.mark.asyncio
async def test_find_by_user_id():
    """Test finding a profile by user ID."""
    mock_session = AsyncMock()
    test_id = uuid4()
    
    profile_model = UserProfileSQLAlchemy(
        user_id=test_id,
        occupation="Engineer",
        age_range="25-34",
        goals_summary="Build a startup",
        experience_level="Senior",
    )
    
    mock_result = Mock()
    mock_result.scalars = Mock(return_value=Mock(first=Mock(return_value=profile_model)))
    mock_session.execute = AsyncMock(return_value=mock_result)
    
    repo = SQLUserProfileRepository(mock_session)
    found_profile = await repo.find_by_user_id(str(test_id))
    
    assert found_profile is not None
    assert found_profile.occupation == "Engineer"
    assert found_profile.user_id == str(test_id)