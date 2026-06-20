"""Data Transfer Objects for User Intelligence application."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, List, Optional

from cortex.modules.user_intelligence.domain.value_objects import (
    CoachingStyle,
    EnergyLevel,
    LevelValue,
    MoodLevel,
    MotivationLevel,
    NotificationFrequency,
    StressLevel,
    WorkSchedule,
)


@dataclass
class CreateUserDTO:
    """DTO for creating a user."""

    name: str
    email: str
    timezone: str


@dataclass
class UpdateProfileDTO:
    """DTO for updating user profile."""

    user_id: str
    occupation: Optional[str] = None
    age_range: Optional[str] = None
    goals_summary: Optional[str] = None
    experience_level: Optional[str] = None


@dataclass
class UpdatePreferencesDTO:
    """DTO for updating user preferences."""

    user_id: str
    coaching_style: Optional[str] = None
    notification_frequency: Optional[str] = None
    work_schedule: Optional[str] = None
    preferred_focus_duration: Optional[int] = None


@dataclass
class CreateCheckInDTO:
    """DTO for creating a daily check-in."""

    user_id: str
    energy_level: int
    mood_level: int
    stress_level: int
    motivation_level: int
    notes: Optional[str] = None


@dataclass
class UserResponseDTO:
    """DTO for user response."""

    id: str
    email: str
    name: str
    timezone: str
    created_at: datetime
    updated_at: datetime
    status: str


@dataclass
class UserProfileResponseDTO:
    """DTO for user profile response."""

    user_id: str
    occupation: Optional[str]
    age_range: Optional[str]
    goals_summary: Optional[str]
    experience_level: Optional[str]


@dataclass
class UserPreferencesResponseDTO:
    """DTO for user preferences response."""

    user_id: str
    coaching_style: str
    notification_frequency: str
    work_schedule: str
    preferred_focus_duration: Optional[int]


@dataclass
class DailyCheckInResponseDTO:
    """DTO for daily check-in response."""

    id: str
    user_id: str
    energy_level: int
    mood_level: int
    stress_level: int
    motivation_level: int
    notes: Optional[str]
    created_at: datetime


@dataclass
class UserContextDTO:
    """DTO for user context response."""

    user: Optional[UserResponseDTO]
    profile: Optional[UserProfileResponseDTO]
    preferences: Optional[UserPreferencesResponseDTO]
    latest_checkin: Optional[DailyCheckInResponseDTO]
    flow_score: Optional[int] = None
    behavior_signals: Optional[List[Dict[str, Any]]] = None
    latest_focus_session: Optional[Dict[str, Any]] = None
    insights: Optional[Dict[str, Any]] = None


# --- Sprint 2 DTOs ---


@dataclass
class StartFocusSessionDTO:
    """DTO for starting a focus session."""

    user_id: str
    task_description: str
    session_type: str


@dataclass
class EndFocusSessionDTO:
    """DTO for ending a focus session."""

    session_id: str
    ended_at: Optional[datetime] = None


@dataclass
class RegisterInterruptionDTO:
    """DTO for registering an interruption."""

    focus_session_id: str
    type: str
    severity: str
    description: Optional[str] = None


@dataclass
class FocusSessionResponseDTO:
    """DTO for focus session response."""

    id: str
    user_id: str
    task_description: str
    session_type: str
    started_at: datetime
    status: str
    ended_at: Optional[datetime]
    duration_minutes: Optional[int]
    created_at: datetime


@dataclass
class InterruptionResponseDTO:
    """DTO for interruption response."""

    id: str
    focus_session_id: str
    type: str
    severity: str
    description: Optional[str]
    created_at: datetime


@dataclass
class FlowScoreResponseDTO:
    """DTO for flow score response."""

    flow_score: int
    signals: List[str]


@dataclass
class InsightsResponseDTO:
    """DTO for behavioral insights response."""

    best_focus_hours: List[str]
    average_session_duration: int
    top_interruptions: List[str]
    consistency_score: int