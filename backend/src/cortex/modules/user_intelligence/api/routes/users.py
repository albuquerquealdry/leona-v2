"""FastAPI routes for User Intelligence API."""

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from cortex.infrastructure.persistence.database import Database
from cortex.modules.user_intelligence.application.dto import (
    CreateCheckInDTO,
    CreateUserDTO,
    UpdatePreferencesDTO,
    UpdateProfileDTO,
)
from cortex.modules.user_intelligence.application.use_cases import (
    CreateCheckInUseCase,
    CreateUserUseCase,
    GetUserContextUseCase,
    GetUserUseCase,
    UpdatePreferencesUseCase,
    UpdateProfileUseCase,
)
from cortex.modules.user_intelligence.api.schemas import (
    CreateCheckInRequest,
    CreateUserRequest,
    DailyCheckInResponse,
    UpdatePreferencesRequest,
    UpdateProfileRequest,
    UserContextResponse,
    UserProfileResponse,
    UserPreferencesResponse,
    UserResponse,
)
from cortex.modules.user_intelligence.infrastructure.persistence.repositories import (
    SQLDailyCheckInRepository,
    SQLUserPreferencesRepository,
    SQLUserProfileRepository,
    SQLUserRepository,
)


router = APIRouter(prefix="/users", tags=["users"])


async def get_database() -> Database:
    """Dependency to get database instance."""
    from cortex.main import db
    return db


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    request: CreateUserRequest, db: Database = Depends(get_database)
) -> UserResponse:
    """Create a new user."""
    async with db.get_session() as session:
        user_repository = SQLUserRepository(session)
        use_case = CreateUserUseCase(user_repository)

        dto = CreateUserDTO(
            name=request.name,
            email=request.email,
            timezone=request.timezone,
        )

        try:
            user_response = await use_case.execute(dto)
            return UserResponse(
                id=user_response.id,
                email=user_response.email,
                name=user_response.name,
                timezone=user_response.timezone,
                created_at=user_response.created_at,
                updated_at=user_response.updated_at,
                status=user_response.status,
            )
        except Exception as e:
            if "already exists" in str(e):
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail=f"Email {request.email} already exists",
                )
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(e),
            )


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: str, db: Database = Depends(get_database)
) -> UserResponse:
    """Get a user by ID."""
    async with db.get_session() as session:
        user_repository = SQLUserRepository(session)
        use_case = GetUserUseCase(user_repository)

        user_response = await use_case.execute(user_id)

        if not user_response:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User {user_id} not found",
            )

        return UserResponse(
            id=user_response.id,
            email=user_response.email,
            name=user_response.name,
            timezone=user_response.timezone,
            created_at=user_response.created_at,
            updated_at=user_response.updated_at,
            status=user_response.status,
        )


@router.put("/{user_id}/profile", response_model=UserProfileResponse)
async def update_profile(
    user_id: str,
    request: UpdateProfileRequest,
    db: Database = Depends(get_database),
) -> UserProfileResponse:
    """Update user profile."""
    async with db.get_session() as session:
        user_repository = SQLUserRepository(session)
        profile_repository = SQLUserProfileRepository(session)
        use_case = UpdateProfileUseCase(user_repository, profile_repository)

        dto = UpdateProfileDTO(
            user_id=user_id,
            occupation=request.occupation,
            age_range=request.age_range,
            goals_summary=request.goals_summary,
            experience_level=request.experience_level,
        )

        try:
            profile_response = await use_case.execute(dto)
            return UserProfileResponse(
                user_id=profile_response.user_id,
                occupation=profile_response.occupation,
                age_range=profile_response.age_range,
                goals_summary=profile_response.goals_summary,
                experience_level=profile_response.experience_level,
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(e),
            )


@router.put("/{user_id}/preferences", response_model=UserPreferencesResponse)
async def update_preferences(
    user_id: str,
    request: UpdatePreferencesRequest,
    db: Database = Depends(get_database),
) -> UserPreferencesResponse:
    """Update user preferences."""
    async with db.get_session() as session:
        user_repository = SQLUserRepository(session)
        preferences_repository = SQLUserPreferencesRepository(session)
        use_case = UpdatePreferencesUseCase(user_repository, preferences_repository)

        dto = UpdatePreferencesDTO(
            user_id=user_id,
            coaching_style=request.coaching_style,
            notification_frequency=request.notification_frequency,
            work_schedule=request.work_schedule,
            preferred_focus_duration=request.preferred_focus_duration,
        )

        try:
            preferences_response = await use_case.execute(dto)
            return UserPreferencesResponse(
                user_id=preferences_response.user_id,
                coaching_style=preferences_response.coaching_style,
                notification_frequency=preferences_response.notification_frequency,
                work_schedule=preferences_response.work_schedule,
                preferred_focus_duration=preferences_response.preferred_focus_duration,
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(e),
            )


@router.post("/{user_id}/checkins", response_model=DailyCheckInResponse)
async def create_check_in(
    user_id: str,
    request: CreateCheckInRequest,
    db: Database = Depends(get_database),
) -> DailyCheckInResponse:
    """Create a daily check-in."""
    async with db.get_session() as session:
        user_repository = SQLUserRepository(session)
        check_in_repository = SQLDailyCheckInRepository(session)
        use_case = CreateCheckInUseCase(user_repository, check_in_repository)

        dto = CreateCheckInDTO(
            user_id=user_id,
            energy_level=request.energy_level,
            mood_level=request.mood_level,
            stress_level=request.stress_level,
            motivation_level=request.motivation_level,
            notes=request.notes,
        )

        try:
            check_in_response = await use_case.execute(dto)
            return DailyCheckInResponse(
                id=check_in_response.id,
                user_id=check_in_response.user_id,
                energy_level=check_in_response.energy_level,
                mood_level=check_in_response.mood_level,
                stress_level=check_in_response.stress_level,
                motivation_level=check_in_response.motivation_level,
                notes=check_in_response.notes,
                created_at=check_in_response.created_at,
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(e),
            )


@router.get("/{user_id}/context", response_model=UserContextResponse)
async def get_user_context(
    user_id: str, db: Database = Depends(get_database)
) -> UserContextResponse:
    """Get user context."""
    async with db.get_session() as session:
        user_repository = SQLUserRepository(session)
        profile_repository = SQLUserProfileRepository(session)
        preferences_repository = SQLUserPreferencesRepository(session)
        check_in_repository = SQLDailyCheckInRepository(session)
        use_case = GetUserContextUseCase(
            user_repository, profile_repository, preferences_repository, check_in_repository
        )

        context_response = await use_case.execute(user_id)

        return UserContextResponse(
            user=context_response.user,
            profile=context_response.profile,
            preferences=context_response.preferences,
            latest_checkin=context_response.latest_checkin,
        )