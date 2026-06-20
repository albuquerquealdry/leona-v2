"""Repository interfaces for User Intelligence domain."""

from abc import ABC, abstractmethod
from typing import List, Optional

from cortex.modules.user_intelligence.domain.entities import (
    BehaviorSignal,
    DailyCheckIn,
    FocusSession,
    Interruption,
    User,
    UserProfile,
    UserPreferences,
)
from cortex.modules.user_intelligence.domain.value_objects import (
    CoachingStyle,
    NotificationFrequency,
    WorkSchedule,
)


class UserRepository(ABC):
    """Abstract repository for User entities."""

    @abstractmethod
    async def save(self, user: User) -> User:
        """Save a user."""
        pass

    @abstractmethod
    async def find_by_id(self, user_id: str) -> Optional[User]:
        """Find a user by ID."""
        pass

    @abstractmethod
    async def find_by_email(self, email: str) -> Optional[User]:
        """Find a user by email."""
        pass

    @abstractmethod
    async def delete(self, user_id: str) -> None:
        """Delete a user."""
        pass


class UserProfileRepository(ABC):
    """Abstract repository for UserProfile entities."""

    @abstractmethod
    async def save(self, profile: UserProfile) -> UserProfile:
        """Save a user profile."""
        pass

    @abstractmethod
    async def find_by_user_id(self, user_id: str) -> Optional[UserProfile]:
        """Find a profile by user ID."""
        pass

    @abstractmethod
    async def delete(self, user_id: str) -> None:
        """Delete a profile."""
        pass


class UserPreferencesRepository(ABC):
    """Abstract repository for UserPreferences entities."""

    @abstractmethod
    async def save(self, preferences: UserPreferences) -> UserPreferences:
        """Save user preferences."""
        pass

    @abstractmethod
    async def find_by_user_id(self, user_id: str) -> Optional[UserPreferences]:
        """Find preferences by user ID."""
        pass

    @abstractmethod
    async def delete(self, user_id: str) -> None:
        """Delete preferences."""
        pass


class DailyCheckInRepository(ABC):
    """Abstract repository for DailyCheckIn entities."""

    @abstractmethod
    async def save(self, check_in: DailyCheckIn) -> DailyCheckIn:
        """Save a check-in."""
        pass

    @abstractmethod
    async def find_by_id(self, check_in_id: str) -> Optional[DailyCheckIn]:
        """Find a check-in by ID."""
        pass

    @abstractmethod
    async def find_by_user_id(self, user_id: str, limit: int = 10) -> List[DailyCheckIn]:
        """Find check-ins by user ID."""
        pass

    @abstractmethod
    async def find_latest_by_user_id(self, user_id: str) -> Optional[DailyCheckIn]:
        """Find latest check-in by user ID."""
        pass

    @abstractmethod
    async def delete(self, check_in_id: str) -> None:
        """Delete a check-in."""
        pass


class FocusSessionRepository(ABC):
    """Abstract repository for FocusSession entities."""

    @abstractmethod
    async def save(self, session: FocusSession) -> FocusSession:
        """Save a focus session."""
        pass

    @abstractmethod
    async def find_by_id(self, session_id: str) -> Optional[FocusSession]:
        """Find a focus session by ID."""
        pass

    @abstractmethod
    async def find_by_user_id(self, user_id: str, limit: int = 50) -> List[FocusSession]:
        """Find focus sessions by user ID."""
        pass

    @abstractmethod
    async def find_latest_by_user_id(self, user_id: str) -> Optional[FocusSession]:
        """Find latest focus session by user ID."""
        pass

    @abstractmethod
    async def find_completed_by_user_id(self, user_id: str, limit: int = 50) -> List[FocusSession]:
        """Find completed focus sessions by user ID."""
        pass

    @abstractmethod
    async def delete(self, session_id: str) -> None:
        """Delete a focus session."""
        pass


class InterruptionRepository(ABC):
    """Abstract repository for Interruption entities."""

    @abstractmethod
    async def save(self, interruption: Interruption) -> Interruption:
        """Save an interruption."""
        pass

    @abstractmethod
    async def find_by_session_id(self, session_id: str) -> List[Interruption]:
        """Find interruptions by session ID."""
        pass

    @abstractmethod
    async def find_by_user_id(self, user_id: str, limit: int = 100) -> List[Interruption]:
        """Find interruptions by user ID."""
        pass

    @abstractmethod
    async def delete(self, interruption_id: str) -> None:
        """Delete an interruption."""
        pass


class BehaviorSignalRepository(ABC):
    """Abstract repository for BehaviorSignal entities."""

    @abstractmethod
    async def save(self, signal: BehaviorSignal) -> BehaviorSignal:
        """Save a behavior signal."""
        pass

    @abstractmethod
    async def find_by_user_id(self, user_id: str, limit: int = 50) -> List[BehaviorSignal]:
        """Find behavior signals by user ID."""
        pass

    @abstractmethod
    async def delete(self, signal_id: str) -> None:
        """Delete a behavior signal."""
        pass