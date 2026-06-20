"""Unit tests for User entity."""

import pytest
from datetime import datetime
from cortex.core.exceptions import ValidationError
from cortex.modules.user_intelligence.domain.entities import User
from cortex.modules.user_intelligence.domain.value_objects import Status


def test_user_creation():
    """Test user creation with valid data."""
    user = User(
        id="test-id",
        email="test@example.com",
        name="Test User",
        timezone="America/Sao_Paulo",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        status=Status.ACTIVE,
    )
    
    assert user.id == "test-id"
    assert user.email == "test@example.com"
    assert user.name == "Test User"
    assert user.timezone == "America/Sao_Paulo"
    assert user.status == Status.ACTIVE


def test_user_validation_valid_email():
    """Test user validation with valid email."""
    user = User(
        id="test-id",
        email="test@example.com",
        name="Test User",
        timezone="America/Sao_Paulo",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        status=Status.ACTIVE,
    )
    
    user.validate()


def test_user_validation_invalid_email():
    """Test user validation with invalid email."""
    user = User(
        id="test-id",
        email="invalid-email",
        name="Test User",
        timezone="America/Sao_Paulo",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        status=Status.ACTIVE,
    )
    
    with pytest.raises(ValidationError):
        user.validate()


def test_user_validation_missing_timezone():
    """Test user validation with missing timezone."""
    user = User(
        id="test-id",
        email="test@example.com",
        name="Test User",
        timezone="",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        status=Status.ACTIVE,
    )
    
    with pytest.raises(ValidationError):
        user.validate()


def test_user_update():
    """Test user update."""
    user = User(
        id="test-id",
        email="test@example.com",
        name="Test User",
        timezone="America/Sao_Paulo",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        status=Status.ACTIVE,
    )
    
    user.update(name="Updated Name", timezone="America/New_York")
    
    assert user.name == "Updated Name"
    assert user.timezone == "America/New_York"