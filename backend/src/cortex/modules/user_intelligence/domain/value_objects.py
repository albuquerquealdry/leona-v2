"""Value objects for User Intelligence domain."""

from dataclasses import dataclass
from enum import Enum
from typing import Any, Optional

from cortex.core.exceptions import ValidationError


class LevelValue(int):
    """Base class for level values (1-10 scale)."""

    MIN_VALUE = 1
    MAX_VALUE = 10

    def __new__(cls, value: int) -> Any:
        if not isinstance(value, int):
            raise ValidationError(f"{cls.__name__} must be an integer")
        if value < cls.MIN_VALUE or value > cls.MAX_VALUE:
            raise ValidationError(
                f"{cls.__name__} must be between {cls.MIN_VALUE} and {cls.MAX_VALUE}"
            )
        return super().__new__(cls, value)


class EnergyLevel(LevelValue):
    """Energy level value (1-10)."""

    pass


class MoodLevel(LevelValue):
    """Mood level value (1-10)."""

    pass


class StressLevel(LevelValue):
    """Stress level value (1-10)."""

    pass


class MotivationLevel(LevelValue):
    """Motivation level value (1-10)."""

    pass


class CoachingStyle(str, Enum):
    """Coaching style preferences."""

    SUPPORTIVE = "supportive"
    CHALLENGING = "challenging"
    BALANCED = "balanced"


class NotificationFrequency(str, Enum):
    """Notification frequency preferences."""

    IMMEDIATE = "immediate"
    HOURLY = "hourly"
    DAILY = "daily"
    WEEKLY = "weekly"


class WorkSchedule(str, Enum):
    """Work schedule preferences."""

    MORNING = "morning"
    AFTERNOON = "afternoon"
    EVENING = "evening"
    FLEXIBLE = "flexible"


class Status(str, Enum):
    """User status."""

    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"


class SessionType(str, Enum):
    """Focus session types."""

    DEEP_WORK = "deep_work"
    LEARNING = "learning"
    PLANNING = "planning"
    EXECUTION = "execution"
    MEETING = "meeting"


class InterruptionType(str, Enum):
    """Interruption types."""

    PHONE = "phone"
    SOCIAL_MEDIA = "social_media"
    MEETING = "meeting"
    FATIGUE = "fatigue"
    EXTERNAL = "external"
    UNKNOWN = "unknown"


class Severity(str, Enum):
    """Interruption severity."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class SignalType(str, Enum):
    """Behavior signal types."""

    HIGH_ENERGY = "high_energy"
    LOW_ENERGY = "low_energy"
    PROCRASTINATION_RISK = "procrastination_risk"
    FLOW_TENDENCY = "flow_tendency"
    FATIGUE_RISK = "fatigue_risk"
    CONSISTENCY = "consistency"


class SessionStatus(str, Enum):
    """Focus session status."""

    ACTIVE = "active"
    COMPLETED = "completed"


@dataclass
class UserCreatedEvent:
    """Event emitted when a user is created."""

    user_id: str
    email: str
    name: str
    timezone: str
    occurred_at: str


@dataclass
class ProfileUpdatedEvent:
    """Event emitted when user profile is updated."""

    user_id: str
    occupation: Optional[str]
    age_range: Optional[str]
    goals_summary: Optional[str]
    experience_level: Optional[str]
    occurred_at: str


@dataclass
class PreferencesUpdatedEvent:
    """Event emitted when user preferences are updated."""

    user_id: str
    coaching_style: CoachingStyle
    notification_frequency: NotificationFrequency
    work_schedule: WorkSchedule
    preferred_focus_duration: Optional[int]
    occurred_at: str


@dataclass
class DailyCheckInCreatedEvent:
    """Event emitted when a daily check-in is created."""

    check_in_id: str
    user_id: str
    energy_level: EnergyLevel
    mood_level: MoodLevel
    stress_level: StressLevel
    motivation_level: MotivationLevel
    notes: Optional[str]
    occurred_at: str


@dataclass
class FocusSessionStartedEvent:
    """Event emitted when a focus session starts."""

    session_id: str
    user_id: str
    task_description: str
    session_type: SessionType
    started_at: str
    occurred_at: str


@dataclass
class FocusSessionEndedEvent:
    """Event emitted when a focus session ends."""

    session_id: str
    user_id: str
    duration_minutes: int
    ended_at: str
    occurred_at: str


@dataclass
class InterruptionRegisteredEvent:
    """Event emitted when an interruption is registered."""

    interruption_id: str
    focus_session_id: str
    type: InterruptionType
    severity: Severity
    description: Optional[str]
    occurred_at: str


@dataclass
class FlowScoreCalculatedEvent:
    """Event emitted when flow score is calculated."""

    user_id: str
    flow_score: int
    signals: list
    occurred_at: str


@dataclass
class BehaviorSignalCreatedEvent:
    """Event emitted when a behavior signal is created."""

    signal_id: str
    user_id: str
    signal_type: SignalType
    score: float
    occurred_at: str