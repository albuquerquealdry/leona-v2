"""Unit tests for Database class."""

from unittest.mock import AsyncMock, Mock, patch
import pytest
import pytest_asyncio

from cortex.infrastructure.persistence.database import Database


def test_database_initialization():
    """Test Database initialization."""
    with patch('cortex.infrastructure.persistence.database.create_async_engine') as mock_create_engine:
        db = Database("postgresql+asyncpg://test:test@localhost/test")
        mock_create_engine.assert_called_once_with("postgresql+asyncpg://test:test@localhost/test", echo=False)
        assert db.engine is not None