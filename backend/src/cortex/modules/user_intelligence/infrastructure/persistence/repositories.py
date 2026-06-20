"""SQLAlchemy repository implementations for User Intelligence."""

from datetime import datetime
from typing import List, Optional
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from cortex.core.exceptions import (
    ValidationError,
)
from cortex.modules.user_intelligence.domain.entities import (
    BehaviorSignal,
    DailyCheckIn,
    FocusSession,
    Interruption,
    User,
    UserProfile,
    UserPreferences,
)
from cortex.modules.user_intelligence.domain.repositories import (
    BehaviorSignalRepository,
    DailyCheckInRepository,
    FocusSessionRepository,
    InterruptionRepository,
    UserProfileRepository,
    UserPreferencesRepository,
    UserRepository,
)
from cortex.modules.user_intelligence.domain.value_objects import (
    InterruptionType,
    SessionStatus,
    SessionType,
    Severity,
    SignalType,
    Status,
)
from cortex.modules.user_intelligence.infrastructure.persistence.models import (
    BehaviorSignalSQLAlchemy,
    DailyCheckInSQLAlchemy,
    FocusSessionSQLAlchemy,
    InterruptionSQLAlchemy,
    UserProfileSQLAlchemy,
    UserPreferencesSQLAlchemy,
    UserSQLAlchemy,
)


class SQLUserRepository(UserRepository):
    """SQLAlchemy implementation of UserRepository."""

    def __init__(self, session: AsyncSession):
        self.session = session

    async def save(self, user: User) -> User:
        """Save a user."""
        user_model = UserSQLAlchemy(
            id=UUID(user.id),
            email=user.email,
            name=user.name,
            timezone=user.timezone,
            created_at=user.created_at,
            updated_at=user.updated_at,
            status=user.status.value,
        )

        self.session.add(user_model)
        await self.session.flush()
        await self.session.refresh(user_model)

        return User(
            id=str(user_model.id),
            email=user_model.email,
            name=user_model.name,
            timezone=user_model.timezone,
            created_at=user_model.created_at,
            updated_at=user_model.updated_at,
            status=Status(user_model.status),
        )

    async def find_by_id(self, user_id: str) -> Optional[User]:
        """Find a user by ID."""
        result = await self.session.execute(
            select(UserSQLAlchemy).where(UserSQLAlchemy.id == UUID(user_id))
        )
        user_model = result.scalars().first()

        if not user_model:
            return None

        return User(
            id=str(user_model.id),
            email=user_model.email,
            name=user_model.name,
            timezone=user_model.timezone,
            created_at=user_model.created_at,
            updated_at=user_model.updated_at,
            status=Status(user_model.status),
        )

    async def find_by_email(self, email: str) -> Optional[User]:
        """Find a user by email."""
        result = await self.session.execute(
            select(UserSQLAlchemy).where(UserSQLAlchemy.email == email)
        )
        user_model = result.scalars().first()

        if not user_model:
            return None

        return User(
            id=str(user_model.id),
            email=user_model.email,
            name=user_model.name,
            timezone=user_model.timezone,
            created_at=user_model.created_at,
            updated_at=user_model.updated_at,
            status=Status(user_model.status),
        )

    async def delete(self, user_id: str) -> None:
        """Delete a user."""
        result = await self.session.execute(
            select(UserSQLAlchemy).where(UserSQLAlchemy.id == UUID(user_id))
        )
        user_model = result.scalars().first()
        if user_model:
            self.session.delete(user_model)


class SQLUserProfileRepository(UserProfileRepository):
    """SQLAlchemy implementation of UserProfileRepository."""

    def __init__(self, session: AsyncSession):
        self.session = session

    async def save(self, profile: UserProfile) -> UserProfile:
        """Save a user profile."""
        profile_model = UserProfileSQLAlchemy(
            user_id=UUID(profile.user_id),
            occupation=profile.occupation,
            age_range=profile.age_range,
            goals_summary=profile.goals_summary,
            experience_level=profile.experience_level,
        )

        self.session.merge(profile_model)
        await self.session.flush()
        await self.session.refresh(profile_model)

        return UserProfile(
            user_id=str(profile_model.user_id),
            occupation=profile_model.occupation,
            age_range=profile_model.age_range,
            goals_summary=profile_model.goals_summary,
            experience_level=profile_model.experience_level,
        )

    async def find_by_user_id(self, user_id: str) -> Optional[UserProfile]:
        """Find a profile by user ID."""
        result = await self.session.execute(
            select(UserProfileSQLAlchemy).where(UserProfileSQLAlchemy.user_id == UUID(user_id))
        )
        profile_model = result.scalars().first()

        if not profile_model:
            return None

        return UserProfile(
            user_id=str(profile_model.user_id),
            occupation=profile_model.occupation,
            age_range=profile_model.age_range,
            goals_summary=profile_model.goals_summary,
            experience_level=profile_model.experience_level,
        )

    async def delete(self, user_id: str) -> None:
        """Delete a profile."""
        result = await self.session.execute(
            select(UserProfileSQLAlchemy).where(UserProfileSQLAlchemy.user_id == UUID(user_id))
        )
        profile_model = result.scalars().first()
        if profile_model:
            self.session.delete(profile_model)


class SQLUserPreferencesRepository(UserPreferencesRepository):
    """SQLAlchemy implementation of UserPreferencesRepository."""

    def __init__(self, session: AsyncSession):
        self.session = session

    async def save(self, preferences: UserPreferences) -> UserPreferences:
        """Save user preferences."""
        preferences_model = UserPreferencesSQLAlchemy(
            user_id=UUID(preferences.user_id),
            coaching_style=preferences.coaching_style,
            notification_frequency=preferences.notification_frequency,
            work_schedule=preferences.work_schedule,
            preferred_focus_duration=preferences.preferred_focus_duration,
        )

        self.session.merge(preferences_model)
        await self.session.flush()
        await self.session.refresh(preferences_model)

        return UserPreferences(
            user_id=str(preferences_model.user_id),
            coaching_style=preferences_model.coaching_style,
            notification_frequency=preferences_model.notification_frequency,
            work_schedule=preferences_model.work_schedule,
            preferred_focus_duration=preferences_model.preferred_focus_duration,
        )

    async def find_by_user_id(self, user_id: str) -> Optional[UserPreferences]:
        """Find preferences by user ID."""
        result = await self.session.execute(
            select(UserPreferencesSQLAlchemy).where(
                UserPreferencesSQLAlchemy.user_id == UUID(user_id)
            )
        )
        preferences_model = result.scalars().first()

        if not preferences_model:
            return None

        return UserPreferences(
            user_id=str(preferences_model.user_id),
            coaching_style=preferences_model.coaching_style,
            notification_frequency=preferences_model.notification_frequency,
            work_schedule=preferences_model.work_schedule,
            preferred_focus_duration=preferences_model.preferred_focus_duration,
        )

    async def delete(self, user_id: str) -> None:
        """Delete preferences."""
        result = await self.session.execute(
            select(UserPreferencesSQLAlchemy).where(
                UserPreferencesSQLAlchemy.user_id == UUID(user_id)
            )
        )
        preferences_model = result.scalars().first()
        if preferences_model:
            self.session.delete(preferences_model)


class SQLDailyCheckInRepository(DailyCheckInRepository):
    """SQLAlchemy implementation of DailyCheckInRepository."""

    def __init__(self, session: AsyncSession):
        self.session = session

    async def save(self, check_in: DailyCheckIn) -> DailyCheckIn:
        """Save a check-in."""
        from cortex.modules.user_intelligence.domain.value_objects import (
            EnergyLevel,
            MoodLevel,
            MotivationLevel,
            StressLevel,
        )

        check_in_model = DailyCheckInSQLAlchemy(
            id=UUID(check_in.id),
            user_id=UUID(check_in.user_id),
            energy_level=int(check_in.energy_level),
            mood_level=int(check_in.mood_level),
            stress_level=int(check_in.stress_level),
            motivation_level=int(check_in.motivation_level),
            notes=check_in.notes,
            created_at=check_in.created_at,
        )

        self.session.add(check_in_model)
        await self.session.flush()
        await self.session.refresh(check_in_model)

        return DailyCheckIn(
            id=str(check_in_model.id),
            user_id=str(check_in_model.user_id),
            energy_level=EnergyLevel(check_in_model.energy_level),
            mood_level=MoodLevel(check_in_model.mood_level),
            stress_level=StressLevel(check_in_model.stress_level),
            motivation_level=MotivationLevel(check_in_model.motivation_level),
            notes=check_in_model.notes,
            created_at=check_in_model.created_at,
        )

    async def find_by_id(self, check_in_id: str) -> Optional[DailyCheckIn]:
        """Find a check-in by ID."""
        from cortex.modules.user_intelligence.domain.value_objects import (
            EnergyLevel,
            MoodLevel,
            MotivationLevel,
            StressLevel,
        )

        result = await self.session.execute(
            select(DailyCheckInSQLAlchemy).where(DailyCheckInSQLAlchemy.id == UUID(check_in_id))
        )
        check_in_model = result.scalars().first()

        if not check_in_model:
            return None

        return DailyCheckIn(
            id=str(check_in_model.id),
            user_id=str(check_in_model.user_id),
            energy_level=EnergyLevel(check_in_model.energy_level),
            mood_level=MoodLevel(check_in_model.mood_level),
            stress_level=StressLevel(check_in_model.stress_level),
            motivation_level=MotivationLevel(check_in_model.motivation_level),
            notes=check_in_model.notes,
            created_at=check_in_model.created_at,
        )

    async def find_by_user_id(
        self, user_id: str, limit: int = 10
    ) -> List[DailyCheckIn]:
        """Find check-ins by user ID."""
        from cortex.modules.user_intelligence.domain.value_objects import (
            EnergyLevel,
            MoodLevel,
            MotivationLevel,
            StressLevel,
        )

        result = await self.session.execute(
            select(DailyCheckInSQLAlchemy)
            .where(DailyCheckInSQLAlchemy.user_id == UUID(user_id))
            .order_by(DailyCheckInSQLAlchemy.created_at.desc())
            .limit(limit)
        )
        check_in_models = result.scalars().all()

        check_ins = []
        for check_in_model in check_in_models:
            check_ins.append(
                DailyCheckIn(
                    id=str(check_in_model.id),
                    user_id=str(check_in_model.user_id),
                    energy_level=EnergyLevel(check_in_model.energy_level),
                    mood_level=MoodLevel(check_in_model.mood_level),
                    stress_level=StressLevel(check_in_model.stress_level),
                    motivation_level=MotivationLevel(check_in_model.motivation_level),
                    notes=check_in_model.notes,
                    created_at=check_in_model.created_at,
                )
            )

        return check_ins

    async def find_latest_by_user_id(self, user_id: str) -> Optional[DailyCheckIn]:
        """Find latest check-in by user ID."""
        from cortex.modules.user_intelligence.domain.value_objects import (
            EnergyLevel,
            MoodLevel,
            MotivationLevel,
            StressLevel,
        )

        result = await self.session.execute(
            select(DailyCheckInSQLAlchemy)
            .where(DailyCheckInSQLAlchemy.user_id == UUID(user_id))
            .order_by(DailyCheckInSQLAlchemy.created_at.desc())
            .limit(1)
        )
        check_in_model = result.scalars().first()

        if not check_in_model:
            return None

        return DailyCheckIn(
            id=str(check_in_model.id),
            user_id=str(check_in_model.user_id),
            energy_level=EnergyLevel(check_in_model.energy_level),
            mood_level=MoodLevel(check_in_model.mood_level),
            stress_level=StressLevel(check_in_model.stress_level),
            motivation_level=MotivationLevel(check_in_model.motivation_level),
            notes=check_in_model.notes,
            created_at=check_in_model.created_at,
        )

    async def delete(self, check_in_id: str) -> None:
        """Delete a check-in."""
        result = await self.session.execute(
            select(DailyCheckInSQLAlchemy).where(DailyCheckInSQLAlchemy.id == UUID(check_in_id))
        )
        check_in_model = result.scalars().first()
        if check_in_model:
            self.session.delete(check_in_model)


class SQLFocusSessionRepository(FocusSessionRepository):
    """SQLAlchemy implementation of FocusSessionRepository."""

    def __init__(self, session: AsyncSession):
        self.session = session

    async def save(self, session_entity: FocusSession) -> FocusSession:
        """Save a focus session."""
        session_model = FocusSessionSQLAlchemy(
            id=UUID(session_entity.id),
            user_id=UUID(session_entity.user_id),
            task_description=session_entity.task_description,
            session_type=session_entity.session_type.value,
            started_at=session_entity.started_at,
            status=session_entity.status.value,
            ended_at=session_entity.ended_at,
            duration_minutes=session_entity.duration_minutes,
            created_at=session_entity.created_at,
        )

        self.session.merge(session_model)
        await self.session.flush()

        return self._to_entity(session_model)

    async def find_by_id(self, session_id: str) -> Optional[FocusSession]:
        """Find a focus session by ID."""
        result = await self.session.execute(
            select(FocusSessionSQLAlchemy).where(FocusSessionSQLAlchemy.id == UUID(session_id))
        )
        session_model = result.scalars().first()
        if not session_model:
            return None
        return self._to_entity(session_model)

    async def find_by_user_id(self, user_id: str, limit: int = 50) -> List[FocusSession]:
        """Find focus sessions by user ID."""
        result = await self.session.execute(
            select(FocusSessionSQLAlchemy)
            .where(FocusSessionSQLAlchemy.user_id == UUID(user_id))
            .order_by(FocusSessionSQLAlchemy.created_at.desc())
            .limit(limit)
        )
        return [self._to_entity(m) for m in result.scalars().all()]

    async def find_latest_by_user_id(self, user_id: str) -> Optional[FocusSession]:
        """Find latest focus session by user ID."""
        result = await self.session.execute(
            select(FocusSessionSQLAlchemy)
            .where(FocusSessionSQLAlchemy.user_id == UUID(user_id))
            .order_by(FocusSessionSQLAlchemy.created_at.desc())
            .limit(1)
        )
        session_model = result.scalars().first()
        if not session_model:
            return None
        return self._to_entity(session_model)

    async def find_completed_by_user_id(
        self, user_id: str, limit: int = 50
    ) -> List[FocusSession]:
        """Find completed focus sessions by user ID."""
        result = await self.session.execute(
            select(FocusSessionSQLAlchemy)
            .where(
                FocusSessionSQLAlchemy.user_id == UUID(user_id),
                FocusSessionSQLAlchemy.status == SessionStatus.COMPLETED.value,
            )
            .order_by(FocusSessionSQLAlchemy.created_at.desc())
            .limit(limit)
        )
        return [self._to_entity(m) for m in result.scalars().all()]

    async def delete(self, session_id: str) -> None:
        """Delete a focus session."""
        result = await self.session.execute(
            select(FocusSessionSQLAlchemy).where(FocusSessionSQLAlchemy.id == UUID(session_id))
        )
        session_model = result.scalars().first()
        if session_model:
            self.session.delete(session_model)

    @staticmethod
    def _to_entity(m: FocusSessionSQLAlchemy) -> FocusSession:
        """Convert SQLAlchemy model to domain entity."""
        return FocusSession(
            id=str(m.id),
            user_id=str(m.user_id),
            task_description=m.task_description,
            session_type=SessionType(m.session_type),
            started_at=m.started_at,
            status=SessionStatus(m.status),
            ended_at=m.ended_at,
            duration_minutes=m.duration_minutes,
            created_at=m.created_at,
        )


class SQLInterruptionRepository(InterruptionRepository):
    """SQLAlchemy implementation of InterruptionRepository."""

    def __init__(self, session: AsyncSession):
        self.session = session

    async def save(self, interruption: Interruption) -> Interruption:
        """Save an interruption."""
        interruption_model = InterruptionSQLAlchemy(
            id=UUID(interruption.id),
            focus_session_id=UUID(interruption.focus_session_id),
            type=interruption.type.value,
            severity=interruption.severity.value,
            description=interruption.description,
            created_at=interruption.created_at,
        )

        self.session.add(interruption_model)
        await self.session.flush()

        return self._to_entity(interruption_model)

    async def find_by_session_id(self, session_id: str) -> List[Interruption]:
        """Find interruptions by session ID."""
        result = await self.session.execute(
            select(InterruptionSQLAlchemy)
            .where(InterruptionSQLAlchemy.focus_session_id == UUID(session_id))
            .order_by(InterruptionSQLAlchemy.created_at.desc())
        )
        return [self._to_entity(m) for m in result.scalars().all()]

    async def find_by_user_id(self, user_id: str, limit: int = 100) -> List[Interruption]:
        """Find interruptions by user ID via sessions."""
        result = await self.session.execute(
            select(InterruptionSQLAlchemy)
            .join(FocusSessionSQLAlchemy, InterruptionSQLAlchemy.focus_session_id == FocusSessionSQLAlchemy.id)
            .where(FocusSessionSQLAlchemy.user_id == UUID(user_id))
            .order_by(InterruptionSQLAlchemy.created_at.desc())
            .limit(limit)
        )
        return [self._to_entity(m) for m in result.scalars().all()]

    async def delete(self, interruption_id: str) -> None:
        """Delete an interruption."""
        result = await self.session.execute(
            select(InterruptionSQLAlchemy).where(InterruptionSQLAlchemy.id == UUID(interruption_id))
        )
        interruption_model = result.scalars().first()
        if interruption_model:
            self.session.delete(interruption_model)

    @staticmethod
    def _to_entity(m: InterruptionSQLAlchemy) -> Interruption:
        """Convert SQLAlchemy model to domain entity."""
        return Interruption(
            id=str(m.id),
            focus_session_id=str(m.focus_session_id),
            type=InterruptionType(m.type),
            severity=Severity(m.severity),
            description=m.description,
            created_at=m.created_at,
        )


class SQLBehaviorSignalRepository(BehaviorSignalRepository):
    """SQLAlchemy implementation of BehaviorSignalRepository."""

    def __init__(self, session: AsyncSession):
        self.session = session

    async def save(self, signal: BehaviorSignal) -> BehaviorSignal:
        """Save a behavior signal."""
        import json

        signal_model = BehaviorSignalSQLAlchemy(
            id=UUID(signal.id),
            user_id=UUID(signal.user_id),
            signal_type=signal.signal_type.value,
            score=int(signal.score),
            metadata_json=json.dumps(signal.metadata) if signal.metadata else None,
            created_at=signal.created_at,
        )

        self.session.add(signal_model)
        await self.session.flush()

        return self._to_entity(signal_model)

    async def find_by_user_id(self, user_id: str, limit: int = 50) -> List[BehaviorSignal]:
        """Find behavior signals by user ID."""
        result = await self.session.execute(
            select(BehaviorSignalSQLAlchemy)
            .where(BehaviorSignalSQLAlchemy.user_id == UUID(user_id))
            .order_by(BehaviorSignalSQLAlchemy.created_at.desc())
            .limit(limit)
        )
        return [self._to_entity(m) for m in result.scalars().all()]

    async def delete(self, signal_id: str) -> None:
        """Delete a behavior signal."""
        result = await self.session.execute(
            select(BehaviorSignalSQLAlchemy).where(BehaviorSignalSQLAlchemy.id == UUID(signal_id))
        )
        signal_model = result.scalars().first()
        if signal_model:
            self.session.delete(signal_model)

    @staticmethod
    def _to_entity(m: BehaviorSignalSQLAlchemy) -> BehaviorSignal:
        """Convert SQLAlchemy model to domain entity."""
        import json

        metadata = None
        if m.metadata_json:
            try:
                metadata = json.loads(m.metadata_json)
            except (json.JSONDecodeError, TypeError):
                metadata = None

        return BehaviorSignal(
            id=str(m.id),
            user_id=str(m.user_id),
            signal_type=SignalType(m.signal_type),
            score=float(m.score),
            metadata=metadata,
            created_at=m.created_at,
        )