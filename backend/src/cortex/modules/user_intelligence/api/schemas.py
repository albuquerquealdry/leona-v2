"""Pydantic schemas for User Intelligence API."""

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, EmailStr, Field, field_validator


class CreateUserRequest(BaseModel):
    """Request schema for creating a user."""

    name: str = Field(..., min_length=1, max_length=255)
    email: EmailStr
    timezone: str = Field(..., min_length=1, max_length=100)


class UpdateProfileRequest(BaseModel):
    """Request schema for updating user profile."""

    occupation: Optional[str] = Field(None, max_length=255)
    age_range: Optional[str] = Field(None, max_length=50)
    goals_summary: Optional[str] = Field(None, max_length=1000)
    experience_level: Optional[str] = Field(None, max_length=100)


class UpdatePreferencesRequest(BaseModel):
    """Request schema for updating user preferences."""

    coaching_style: Optional[str] = Field(None, pattern="^(supportive|challenging|balanced)$")
    notification_frequency: Optional[str] = Field(
        None, pattern="^(immediate|hourly|daily|weekly)$"
    )
    work_schedule: Optional[str] = Field(
        None, pattern="^(morning|afternoon|evening|flexible)$"
    )
    preferred_focus_duration: Optional[int] = Field(None, gt=0, le=480)


class CreateCheckInRequest(BaseModel):
    """Request schema for creating a daily check-in."""

    energy_level: int = Field(..., ge=1, le=10)
    mood_level: int = Field(..., ge=1, le=10)
    stress_level: int = Field(..., ge=1, le=10)
    motivation_level: int = Field(..., ge=1, le=10)
    notes: Optional[str] = Field(None, max_length=1000)


class UserResponse(BaseModel):
    """Response schema for user."""

    id: str
    email: str
    name: str
    timezone: str
    created_at: datetime
    updated_at: datetime
    status: str

    class Config:
        from_attributes = True


class UserProfileResponse(BaseModel):
    """Response schema for user profile."""

    user_id: str
    occupation: Optional[str]
    age_range: Optional[str]
    goals_summary: Optional[str]
    experience_level: Optional[str]

    class Config:
        from_attributes = True


class UserPreferencesResponse(BaseModel):
    """Response schema for user preferences."""

    user_id: str
    coaching_style: str
    notification_frequency: str
    work_schedule: str
    preferred_focus_duration: Optional[int]

    class Config:
        from_attributes = True


class DailyCheckInResponse(BaseModel):
    """Response schema for daily check-in."""

    id: str
    user_id: str
    energy_level: int
    mood_level: int
    stress_level: int
    motivation_level: int
    notes: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class UserContextResponse(BaseModel):
    """Response schema for user context."""

    user: Optional[UserResponse] = None
    profile: Optional[UserProfileResponse] = None
    preferences: Optional[UserPreferencesResponse] = None
    latest_checkin: Optional[DailyCheckInResponse] = None
    flow_score: Optional[int] = None
    behavior_signals: Optional[List[dict]] = None
    latest_focus_session: Optional[dict] = None
    insights: Optional[dict] = None


# --- Sprint 2 Schemas ---


class StartFocusSessionRequest(BaseModel):
    """Request schema for starting a focus session."""

    task_description: str = Field(..., min_length=1, max_length=1000)
    session_type: str = Field(
        ..., pattern="^(deep_work|learning|planning|execution|meeting)$"
    )


class EndFocusSessionRequest(BaseModel):
    """Request schema for ending a focus session."""

    ended_at: Optional[datetime] = None


class RegisterInterruptionRequest(BaseModel):
    """Request schema for registering an interruption."""

    type: str = Field(
        ..., pattern="^(phone|social_media|meeting|fatigue|external|unknown)$"
    )
    severity: str = Field(..., pattern="^(low|medium|high)$")
    description: Optional[str] = Field(None, max_length=1000)


class FocusSessionResponse(BaseModel):
    """Response schema for focus session."""

    id: str
    user_id: str
    task_description: str
    session_type: str
    started_at: datetime
    status: str
    ended_at: Optional[datetime]
    duration_minutes: Optional[int]
    created_at: datetime

    class Config:
        from_attributes = True


class InterruptionResponse(BaseModel):
    """Response schema for interruption."""

    id: str
    focus_session_id: str
    type: str
    severity: str
    description: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class FlowScoreResponse(BaseModel):
    """Response schema for flow score."""

    flow_score: int
    signals: List[str]


class InsightsResponse(BaseModel):
    """Response schema for insights."""

    best_focus_hours: List[str]
    average_session_duration: int
    top_interruptions: List[str]
    consistency_score: int