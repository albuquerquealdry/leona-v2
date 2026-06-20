"""Use cases for User Intelligence application."""

from datetime import datetime
from typing import Optional
import uuid

from cortex.core.exceptions import (
    BusinessRuleError,
    DuplicateEmailError,
    ValidationError,
)
from cortex.modules.user_intelligence.application.dto import (
    CreateCheckInDTO,
    CreateUserDTO,
    DailyCheckInResponseDTO,
    UpdatePreferencesDTO,
    UpdateProfileDTO,
    UserContextDTO,
    UserProfileResponseDTO,
    UserPreferencesResponseDTO,
    UserResponseDTO,
)
from cortex.modules.user_intelligence.domain.entities import (
    DailyCheckIn,
    User,
    UserProfile,
    UserPreferences,
)
from cortex.modules.user_intelligence.domain.repositories import (
    DailyCheckInRepository,
    UserProfileRepository,
    UserPreferencesRepository,
    UserRepository,
)
from cortex.modules.user_intelligence.domain.value_objects import (
    CoachingStyle,
    DailyCheckInCreatedEvent,
    EnergyLevel,
    MoodLevel,
    MotivationLevel,
    NotificationFrequency,
    PreferencesUpdatedEvent,
    ProfileUpdatedEvent,
    Status,
    StressLevel,
    UserCreatedEvent,
    WorkSchedule,
)


class CreateUserUseCase:
    """Use case for creating a user."""

    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    async def execute(self, dto: CreateUserDTO) -> UserResponseDTO:
        """Execute user creation."""
        existing_user = await self.user_repository.find_by_email(dto.email)
        if existing_user:
            raise DuplicateEmailError(f"Email {dto.email} already exists")

        user = User(
            id=str(uuid.uuid4()),
            email=dto.email,
            name=dto.name,
            timezone=dto.timezone,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
            status=Status.ACTIVE,
        )

        user.validate()

        saved_user = await self.user_repository.save(user)

        event = UserCreatedEvent(
            user_id=saved_user.id,
            email=saved_user.email,
            name=saved_user.name,
            timezone=saved_user.timezone,
            occurred_at=datetime.utcnow().isoformat(),
        )

        return UserResponseDTO(
            id=saved_user.id,
            email=saved_user.email,
            name=saved_user.name,
            timezone=saved_user.timezone,
            created_at=saved_user.created_at,
            updated_at=saved_user.updated_at,
            status=saved_user.status.value,
        )


class GetUserUseCase:
    """Use case for getting a user."""

    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    async def execute(self, user_id: str) -> Optional[UserResponseDTO]:
        """Execute get user."""
        user = await self.user_repository.find_by_id(user_id)
        if not user:
            return None

        return UserResponseDTO(
            id=user.id,
            email=user.email,
            name=user.name,
            timezone=user.timezone,
            created_at=user.created_at,
            updated_at=user.updated_at,
            status=user.status.value,
        )


class UpdateProfileUseCase:
    """Use case for updating user profile."""

    def __init__(
        self,
        user_repository: UserRepository,
        profile_repository: UserProfileRepository,
    ):
        self.user_repository = user_repository
        self.profile_repository = profile_repository

    async def execute(self, dto: UpdateProfileDTO) -> UserProfileResponseDTO:
        """Execute profile update."""
        user = await self.user_repository.find_by_id(dto.user_id)
        if not user:
            raise ValidationError(f"User {dto.user_id} not found")

        existing_profile = await self.profile_repository.find_by_user_id(dto.user_id)

        if existing_profile:
            existing_profile.update(
                occupation=dto.occupation,
                age_range=dto.age_range,
                goals_summary=dto.goals_summary,
                experience_level=dto.experience_level,
            )
            saved_profile = await self.profile_repository.save(existing_profile)
        else:
            new_profile = UserProfile(
                user_id=dto.user_id,
                occupation=dto.occupation,
                age_range=dto.age_range,
                goals_summary=dto.goals_summary,
                experience_level=dto.experience_level,
            )
            saved_profile = await self.profile_repository.save(new_profile)

        event = ProfileUpdatedEvent(
            user_id=saved_profile.user_id,
            occupation=saved_profile.occupation,
            age_range=saved_profile.age_range,
            goals_summary=saved_profile.goals_summary,
            experience_level=saved_profile.experience_level,
            occurred_at=datetime.utcnow().isoformat(),
        )

        return UserProfileResponseDTO(
            user_id=saved_profile.user_id,
            occupation=saved_profile.occupation,
            age_range=saved_profile.age_range,
            goals_summary=saved_profile.goals_summary,
            experience_level=saved_profile.experience_level,
        )


class UpdatePreferencesUseCase:
    """Use case for updating user preferences."""

    def __init__(
        self,
        user_repository: UserRepository,
        preferences_repository: UserPreferencesRepository,
    ):
        self.user_repository = user_repository
        self.preferences_repository = preferences_repository

    async def execute(self, dto: UpdatePreferencesDTO) -> UserPreferencesResponseDTO:
        """Execute preferences update."""
        user = await self.user_repository.find_by_id(dto.user_id)
        if not user:
            raise ValidationError(f"User {dto.user_id} not found")

        existing_preferences = await self.preferences_repository.find_by_user_id(
            dto.user_id
        )

        if existing_preferences:
            existing_preferences.update(
                coaching_style=dto.coaching_style,
                notification_frequency=dto.notification_frequency,
                work_schedule=dto.work_schedule,
                preferred_focus_duration=dto.preferred_focus_duration,
            )
            saved_preferences = await self.preferences_repository.save(
                existing_preferences
            )
        else:
            new_preferences = UserPreferences(
                user_id=dto.user_id,
                coaching_style=dto.coaching_style or "balanced",
                notification_frequency=dto.notification_frequency or "daily",
                work_schedule=dto.work_schedule or "flexible",
                preferred_focus_duration=dto.preferred_focus_duration,
            )
            saved_preferences = await self.preferences_repository.save(new_preferences)

        event = PreferencesUpdatedEvent(
            user_id=saved_preferences.user_id,
            coaching_style=CoachingStyle(saved_preferences.coaching_style),
            notification_frequency=NotificationFrequency(
                saved_preferences.notification_frequency
            ),
            work_schedule=WorkSchedule(saved_preferences.work_schedule),
            preferred_focus_duration=saved_preferences.preferred_focus_duration,
            occurred_at=datetime.utcnow().isoformat(),
        )

        return UserPreferencesResponseDTO(
            user_id=saved_preferences.user_id,
            coaching_style=saved_preferences.coaching_style,
            notification_frequency=saved_preferences.notification_frequency,
            work_schedule=saved_preferences.work_schedule,
            preferred_focus_duration=saved_preferences.preferred_focus_duration,
        )


class CreateCheckInUseCase:
    """Use case for creating a daily check-in."""

    def __init__(
        self,
        user_repository: UserRepository,
        check_in_repository: DailyCheckInRepository,
    ):
        self.user_repository = user_repository
        self.check_in_repository = check_in_repository

    async def execute(self, dto: CreateCheckInDTO) -> DailyCheckInResponseDTO:
        """Execute check-in creation."""
        user = await self.user_repository.find_by_id(dto.user_id)
        if not user:
            raise ValidationError(f"User {dto.user_id} not found")

        check_in = DailyCheckIn(
            id=str(uuid.uuid4()),
            user_id=dto.user_id,
            energy_level=EnergyLevel(dto.energy_level),
            mood_level=MoodLevel(dto.mood_level),
            stress_level=StressLevel(dto.stress_level),
            motivation_level=MotivationLevel(dto.motivation_level),
            notes=dto.notes,
            created_at=datetime.utcnow(),
        )

        check_in.validate()

        saved_check_in = await self.check_in_repository.save(check_in)

        event = DailyCheckInCreatedEvent(
            check_in_id=saved_check_in.id,
            user_id=saved_check_in.user_id,
            energy_level=saved_check_in.energy_level,
            mood_level=saved_check_in.mood_level,
            stress_level=saved_check_in.stress_level,
            motivation_level=saved_check_in.motivation_level,
            notes=saved_check_in.notes,
            occurred_at=saved_check_in.created_at.isoformat(),
        )

        return DailyCheckInResponseDTO(
            id=saved_check_in.id,
            user_id=saved_check_in.user_id,
            energy_level=int(saved_check_in.energy_level),
            mood_level=int(saved_check_in.mood_level),
            stress_level=int(saved_check_in.stress_level),
            motivation_level=int(saved_check_in.motivation_level),
            notes=saved_check_in.notes,
            created_at=saved_check_in.created_at,
        )


class GetUserContextUseCase:
    """Use case for getting user context."""

    def __init__(
        self,
        user_repository: UserRepository,
        profile_repository: UserProfileRepository,
        preferences_repository: UserPreferencesRepository,
        check_in_repository: DailyCheckInRepository,
    ):
        self.user_repository = user_repository
        self.profile_repository = profile_repository
        self.preferences_repository = preferences_repository
        self.check_in_repository = check_in_repository

    async def execute(self, user_id: str) -> UserContextDTO:
        """Execute get user context."""
        user = await self.user_repository.find_by_id(user_id)
        profile = await self.profile_repository.find_by_user_id(user_id)
        preferences = await self.preferences_repository.find_by_user_id(user_id)
        latest_check_in = await self.check_in_repository.find_latest_by_user_id(user_id)

        user_dto = None
        if user:
            user_dto = UserResponseDTO(
                id=user.id,
                email=user.email,
                name=user.name,
                timezone=user.timezone,
                created_at=user.created_at,
                updated_at=user.updated_at,
                status=user.status.value,
            )

        profile_dto = None
        if profile:
            profile_dto = UserProfileResponseDTO(
                user_id=profile.user_id,
                occupation=profile.occupation,
                age_range=profile.age_range,
                goals_summary=profile.goals_summary,
                experience_level=profile.experience_level,
            )

        preferences_dto = None
        if preferences:
            preferences_dto = UserPreferencesResponseDTO(
                user_id=preferences.user_id,
                coaching_style=preferences.coaching_style,
                notification_frequency=preferences.notification_frequency,
                work_schedule=preferences.work_schedule,
                preferred_focus_duration=preferences.preferred_focus_duration,
            )

        check_in_dto = None
        if latest_check_in:
            check_in_dto = DailyCheckInResponseDTO(
                id=latest_check_in.id,
                user_id=latest_check_in.user_id,
                energy_level=int(latest_check_in.energy_level),
                mood_level=int(latest_check_in.mood_level),
                stress_level=int(latest_check_in.stress_level),
                motivation_level=int(latest_check_in.motivation_level),
                notes=latest_check_in.notes,
                created_at=latest_check_in.created_at,
            )

        return UserContextDTO(
            user=user_dto,
            profile=profile_dto,
            preferences=preferences_dto,
            latest_checkin=check_in_dto,
        )