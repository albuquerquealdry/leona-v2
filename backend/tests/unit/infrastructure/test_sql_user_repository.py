"""Unit tests for SQLUserRepository."""

import pytest
from unittest.mock import AsyncMock, Mock
from datetime import datetime
from uuid import uuid4

from sqlalchemy.ext.asyncio import AsyncSession

from cortex.modules.user_intelligence.domain.entities import User
from cortex.modules.user_intelligence.domain.value_objects import Status
from cortex.modules.user_intelligence.infrastructure.persistence.repositories import SQLUserRepository
from cortex.modules.user_intelligence.infrastructure.persistence.models import UserSQLAlchemy


@pytest.mark.asyncio
async def test_save_user():
    """Test saving a user."""
    mock_session = AsyncMock(spec=AsyncSession)
    mock_session.flush = AsyncMock()
    mock_session.refresh = AsyncMock()
    
    # Mock the add method
    mock_session.add = Mock()
    
    # Create a mock result for refresh
    user_model = UserSQLAlchemy(
        id=uuid4(),
        email="test@example.com",
        name="Test User",
        timezone="America/Sao_Paulo",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        status="active",
    )
    
    # Simulate refresh behavior
    async def mock_refresh_fn(instance):
        instance.id = user_model.id
    mock_session.refresh.side_effect = mock_refresh_fn
    
    repo = SQLUserRepository(mock_session)
    
    user = User(
        id=str(uuid4()),
        email="test@example.com",
        name="Test User",
        timezone="America/Sao_Paulo",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        status=Status.ACTIVE,
    )
    
    saved_user = await repo.save(user)
    
    assert saved_user.email == "test@example.com"
    mock_session.add.assert_called_once()
    mock_session.flush.assert_called_once()
    mock_session.refresh.assert_called_once()


@pytest.mark.asyncio
async def test_find_by_id():
    """Test finding a user by ID."""
    mock_session = AsyncMock(spec=AsyncSession)
    test_id = uuid4()
    
    user_model = UserSQLAlchemy(
        id=test_id,
        email="test@example.com",
        name="Test User",
        timezone="America/Sao_Paulo",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        status="active",
    )
    
    mock_result = Mock()
    mock_result.scalars = Mock(return_value=Mock(first=Mock(return_value=user_model)))
    mock_session.execute = AsyncMock(return_value=mock_result)
    
    repo = SQLUserRepository(mock_session)
    found_user = await repo.find_by_id(str(test_id))
    
    assert found_user is not None
    assert found_user.email == "test@example.com"
    assert found_user.id == str(test_id)


@pytest.mark.asyncio
async def test_find_by_email():
    """Test finding a user by email."""
    mock_session = AsyncMock(spec=AsyncSession)
    test_email = "test@example.com"
    test_id = uuid4()
    
    user_model = UserSQLAlchemy(
        id=test_id,
        email=test_email,
        name="Test User",
        timezone="America/Sao_Paulo",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        status="active",
    )
    
    mock_result = Mock()
    mock_result.scalars = Mock(return_value=Mock(first=Mock(return_value=user_model)))
    mock_session.execute = AsyncMock(return_value=mock_result)
    
    repo = SQLUserRepository(mock_session)
    found_user = await repo.find_by_email(test_email)
    
    assert found_user is not None
    assert found_user.email == test_email
    assert found_user.id == str(test_id)


@pytest.mark.asyncio
async def test_find_by_email_not_found():
    """Test finding a non-existent user by email."""
    mock_session = AsyncMock(spec=AsyncSession)
    
    mock_result = Mock()
    mock_result.scalars = Mock(return_value=Mock(first=Mock(return_value=None)))
    mock_session.execute = AsyncMock(return_value=mock_result)
    
    repo = SQLUserRepository(mock_session)
    found_user = await repo.find_by_email("nonexistent@example.com")
    
    assert found_user is None


@pytest.mark.asyncio
async def test_delete_user():
    """Test deleting a user."""
    mock_session = AsyncMock(spec=AsyncSession)
    test_id = uuid4()
    
    user_model = UserSQLAlchemy(
        id=test_id,
        email="test@example.com",
        name="Test User",
        timezone="America/Sao_Paulo",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        status="active",
    )
    
    mock_result = Mock()
    mock_result.scalars = Mock(return_value=Mock(first=Mock(return_value=user_model)))
    mock_session.execute = AsyncMock(return_value=mock_result)
    mock_session.delete = Mock()
    
    repo = SQLUserRepository(mock_session)
    await repo.delete(str(test_id))
    
    mock_session.delete.assert_called_once_with(user_model)