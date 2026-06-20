"""Unit tests for GetUserUseCase."""

import pytest
from unittest.mock import AsyncMock, Mock
from datetime import datetime

from cortex.modules.user_intelligence.application.dto import UserResponseDTO
from cortex.modules.user_intelligence.application.use_cases import GetUserUseCase
from cortex.modules.user_intelligence.domain.entities import User
from cortex.modules.user_intelligence.domain.repositories import UserRepository
from cortex.modules.user_intelligence.domain.value_objects import Status


@pytest.mark.asyncio
async def test_get_user_success():
    """Test successful user retrieval."""
    mock_repository = Mock(spec=UserRepository)
    
    user_entity = User(
        id="test-id",
        email="test@example.com",
        name="Test User",
        timezone="America/Sao_Paulo",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        status=Status.ACTIVE,
    )
    
    mock_repository.find_by_id = AsyncMock(return_value=user_entity)
    
    use_case = GetUserUseCase(mock_repository)
    result = await use_case.execute("test-id")
    
    assert result is not None
    assert result.id == "test-id"
    assert result.email == "test@example.com"
    mock_repository.find_by_id.assert_called_once_with("test-id")


@pytest.mark.asyncio
async def test_get_user_not_found():
    """Test user retrieval when user doesn't exist."""
    mock_repository = Mock(spec=UserRepository)
    mock_repository.find_by_id = AsyncMock(return_value=None)
    
    use_case = GetUserUseCase(mock_repository)
    result = await use_case.execute("nonexistent-id")
    
    assert result is None
    mock_repository.find_by_id.assert_called_once_with("nonexistent-id")