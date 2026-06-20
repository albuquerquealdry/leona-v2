"""Domain entities for User Intelligence."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, Optional

from cortex.core.exceptions import ValidationError
from cortex.modules.user_intelligence.domain.value_objects import (
    EnergyLevel,
    LevelValue,
    MoodLevel,
    MotivationLevel,
    SessionStatus,
    SessionType,
    Severity,
    SignalType,
    Status,
    StressLevel,
    InterruptionType,
)


@dataclass
class User:
    """User entity representing a system user."""

    id: str
    email: str
    name: str
    timezone: str
    created_at: datetime
    updated_at: datetime
    status: Status = Status.ACTIVE

    def validate_email(self) -> None:
        """Validate email format."""
        if "@" not in self.email or "." not in self.email.split("@")[-1]:
            raise ValidationError("Invalid email format")

    def validate_timezone(self) -> None:
        """Validate timezone."""
        if not self.timezone:
            raise ValidationError("Timezone is required")

    def validate(self) -> None:
        """Validate user entity."""
        self.validate_email()
        self.validate_timezone()

    def update(self, name: Optional[str] = None, timezone: Optional[str] = None) -> None:
        """Update user attributes."""
        if name is not None:
            self.name = name
        if timezone is not None:
            self.timezone = timezone
        self.updated_at = datetime.utcnow()


@dataclass
class UserProfile:
    """User profile entity representing user characteristics."""

    user_id: str
    occupation: Optional[str] = None
    age_range: Optional[str] = None
    goals_summary: Optional[str] = None
    experience_level: Optional[str] = None

    def update(
        self,
        occupation: Optional[str] = None,
        age_range: Optional[str] = None,
        goals_summary: Optional[str] = None,
        experience_level: Optional[str] = None,
    ) -> None:
        """Update profile attributes."""
        if occupation is not None:
            self.occupation = occupation
        if age_range is not None:
            self.age_range = age_range
        if goals_summary is not None:
            self.goals_summary = goals_summary
        if experience_level is not None:
            self.experience_level = experience_level


@dataclass
class UserPreferences:
    """User preferences entity representing user preferences."""

    user_id: str
    coaching_style: str = "balanced"
    notification_frequency: str = "daily"
    work_schedule: str = "flexible"
    preferred_focus_duration: Optional[int] = None

    def update(
        self,
        coaching_style: Optional[str] = None,
        notification_frequency: Optional[str] = None,
        work_schedule: Optional[str] = None,
        preferred_focus_duration: Optional[int] = None,
    ) -> None:
        """Update preferences attributes."""
        if coaching_style is not None:
            self.coaching_style = coaching_style
        if notification_frequency is not None:
            self.notification_frequency = notification_frequency
        if work_schedule is not None:
            self.work_schedule = work_schedule
        if preferred_focus_duration is not None:
            self.preferred_focus_duration = preferred_focus_duration


@dataclass
class DailyCheckIn:
    """Daily check-in entity representing user's daily state."""

    id: str
    user_id: str
    energy_level: EnergyLevel
    mood_level: MoodLevel
    stress_level: StressLevel
    motivation_level: MotivationLevel
    notes: Optional[str] = None
    created_at: datetime = field(default_factory=datetime.utcnow)

    def validate_levels(self) -> None:
        """Validate all level values."""
        if not isinstance(self.energy_level, LevelValue):
            raise ValidationError("Energy level must be a valid LevelValue")
        if not isinstance(self.mood_level, LevelValue):
            raise ValidationError("Mood level must be a valid LevelValue")
        if not isinstance(self.stress_level, LevelValue):
            raise ValidationError("Stress level must be a valid LevelValue")
        if not isinstance(self.motivation_level, LevelValue):
            raise ValidationError("Motivation level must be a valid LevelValue")

    def validate(self) -> None:
        """Validate check-in entity."""
        self.validate_levels()


@dataclass
class FocusSession:
    """Focus session entity representing a period of focused work."""

    id: str
    user_id: str
    task_description: str
    session_type: SessionType
    started_at: datetime
    status: SessionStatus = SessionStatus.ACTIVE
    ended_at: Optional[datetime] = None
    duration_minutes: Optional[int] = None
    created_at: datetime = field(default_factory=datetime.utcnow)

    def validate(self) -> None:
        """Validate focus session entity."""
        if not self.task_description or not self.task_description.strip():
            raise ValidationError("Task description is required")
        if not isinstance(self.session_type, SessionType):
            raise ValidationError("Invalid session type")

    def finish(self, ended_at: datetime) -> None:
        """Finish the focus session."""
        if self.status == SessionStatus.COMPLETED:
            raise ValidationError("Session is already completed")
        if ended_at <= self.started_at:
            raise ValidationError("ended_at must be after started_at")
        self.ended_at = ended_at
        delta = ended_at - self.started_at
        self.duration_minutes = int(delta.total_seconds() / 60)
        if self.duration_minutes <= 0:
            raise ValidationError("duration_minutes must be greater than 0")
        self.status = SessionStatus.COMPLETED

    @property
    def is_completed(self) -> bool:
        """Check if session is completed."""
        return self.status == SessionStatus.COMPLETED


@dataclass
class Interruption:
    """Interruption entity representing events that break focus."""

    id: str
    focus_session_id: str
    type: InterruptionType
    severity: Severity
    description: Optional[str] = None
    created_at: datetime = field(default_factory=datetime.utcnow)

    def validate(self) -> None:
        """Validate interruption entity."""
        if not isinstance(self.type, InterruptionType):
            raise ValidationError("Invalid interruption type")
        if not isinstance(self.severity, Severity):
            raise ValidationError("Invalid severity")


@dataclass
class BehaviorSignal:
    """Behavior signal entity representing inferred patterns."""

    id: str
    user_id: str
    signal_type: SignalType
    score: float
    metadata: Optional[Dict[str, Any]] = None
    created_at: datetime = field(default_factory=datetime.utcnow)

    def validate(self) -> None:
        """Validate behavior signal entity."""
        if not isinstance(self.signal_type, SignalType):
            raise ValidationError("Invalid signal type")
        if self.score < 0 or self.score > 100:
            raise ValidationError("Score must be between 0 and 100")


@dataclass
class FlowScore:
    """Flow score entity representing the calculated flow score."""

    user_id: str
    score: int
    signals: list
    created_at: datetime = field(default_factory=datetime.utcnow)

    def validate(self) -> None:
        """Validate flow score entity."""
        if self.score < 0 or self.score > 100:
            raise ValidationError("Flow score must be between 0 and 100")