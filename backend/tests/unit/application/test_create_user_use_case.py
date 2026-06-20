"""Unit tests for CreateUserUseCase."""

import pytest
from unittest.mock import AsyncMock, Mock
from datetime import datetime

from cortex.core.exceptions import DuplicateEmailError
from cortex.modules.user_intelligence.application.dto import CreateUserDTO
from cortex.modules.user_intelligence.application.use_cases import CreateUserUseCase
from cortex.modules.user_intelligence.domain.entities import User
from cortex.modules.user_intelligence.domain.repositories import UserRepository
from cortex.modules.user_intelligence.domain.value_objects import Status


@pytest.mark.asyncio
async def test_create_user_success():
    """Test successful user creation."""
    mock_repository = Mock(spec=UserRepository)
    mock_repository.find_by_email = AsyncMock(return_value=None)
    mock_repository.save = AsyncMock(return_value=User(
        id="test-id",
        email="test@example.com",
        name="Test User",
        timezone="America/Sao_Paulo",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        status=Status.ACTIVE,
    ))
    
    use_case = CreateUserUseCase(mock_repository)
    dto = CreateUserDTO(
        name="Test User",
        email="test@example.com",
        timezone="America/Sao_Paulo",
    )
    
    result = await use_case.execute(dto)
    
    assert result.email == "test@example.com"
    assert result.name == "Test User"
    assert result.timezone == "America/Sao_Paulo"
    mock_repository.find_by_email.assert_called_once_with("test@example.com")
    mock_repository.save.assert_called_once()


@pytest.mark.asyncio
async def test_create_user_duplicate_email():
    """Test user creation with duplicate email."""
    mock_repository = Mock(spec=UserRepository)
    mock_repository.find_by_email = AsyncMock(return_value=User(
        id="existing-id",
        email="test@example.com",
        name="Existing User",
        timezone="America/Sao_Paulo",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        status=Status.ACTIVE,
    ))
    
    use_case = CreateUserUseCase(mock_repository)
    dto = CreateUserDTO(
        name="Test User",
        email="test@example.com",
        timezone="America/Sao_Paulo",
    )
    
    with pytest.raises(DuplicateEmailError):
        await use_case.execute(dto)
    
    mock_repository.find_by_email.assert_called_once_with("test@example.com")
    mock_repository.save.assert_not_called()