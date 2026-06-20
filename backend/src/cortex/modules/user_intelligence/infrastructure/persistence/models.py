"""SQLAlchemy models for User Intelligence persistence."""

from datetime import datetime
from sqlalchemy import Column, DateTime, Enum, ForeignKey, Integer, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from cortex.infrastructure.persistence.base import Base


class UserSQLAlchemy(Base):
    """SQLAlchemy model for User entity."""

    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    name = Column(String(255), nullable=False)
    timezone = Column(String(100), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    status = Column(
        Enum("active", "inactive", "suspended", name="user_status"),
        default="active",
        nullable=False,
    )

    profile = relationship("UserProfileSQLAlchemy", back_populates="user", uselist=False)
    preferences = relationship("UserPreferencesSQLAlchemy", back_populates="user", uselist=False)
    check_ins = relationship("DailyCheckInSQLAlchemy", back_populates="user")


class UserProfileSQLAlchemy(Base):
    """SQLAlchemy model for UserProfile entity."""

    __tablename__ = "user_profiles"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), primary_key=True)
    occupation = Column(String(255), nullable=True)
    age_range = Column(String(50), nullable=True)
    goals_summary = Column(String(1000), nullable=True)
    experience_level = Column(String(100), nullable=True)

    user = relationship("UserSQLAlchemy", back_populates="profile")


class UserPreferencesSQLAlchemy(Base):
    """SQLAlchemy model for UserPreferences entity."""

    __tablename__ = "user_preferences"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), primary_key=True)
    coaching_style = Column(
        Enum("supportive", "challenging", "balanced", name="coaching_style"),
        default="balanced",
        nullable=False,
    )
    notification_frequency = Column(
        Enum("immediate", "hourly", "daily", "weekly", name="notification_frequency"),
        default="daily",
        nullable=False,
    )
    work_schedule = Column(
        Enum("morning", "afternoon", "evening", "flexible", name="work_schedule"),
        default="flexible",
        nullable=False,
    )
    preferred_focus_duration = Column(Integer, nullable=True)

    user = relationship("UserSQLAlchemy", back_populates="preferences")


class DailyCheckInSQLAlchemy(Base):
    """SQLAlchemy model for DailyCheckIn entity."""

    __tablename__ = "daily_checkins"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    energy_level = Column(Integer, nullable=False)
    mood_level = Column(Integer, nullable=False)
    stress_level = Column(Integer, nullable=False)
    motivation_level = Column(Integer, nullable=False)
    notes = Column(String(1000), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)

    user = relationship("UserSQLAlchemy", back_populates="check_ins")


class FocusSessionSQLAlchemy(Base):
    """SQLAlchemy model for FocusSession entity."""

    __tablename__ = "focus_sessions"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    task_description = Column(String(1000), nullable=False)
    session_type = Column(
        Enum("deep_work", "learning", "planning", "execution", "meeting", name="session_type"),
        nullable=False,
    )
    started_at = Column(DateTime, nullable=False)
    status = Column(
        Enum("active", "completed", name="session_status"),
        default="active",
        nullable=False,
    )
    ended_at = Column(DateTime, nullable=True)
    duration_minutes = Column(Integer, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)

    interruptions = relationship("InterruptionSQLAlchemy", back_populates="focus_session")

    user = relationship("UserSQLAlchemy", backref="focus_sessions")


class InterruptionSQLAlchemy(Base):
    """SQLAlchemy model for Interruption entity."""

    __tablename__ = "interruptions"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True)
    focus_session_id = Column(
        UUID(as_uuid=True), ForeignKey("focus_sessions.id"), nullable=False, index=True
    )
    type = Column(
        Enum(
            "phone", "social_media", "meeting", "fatigue", "external", "unknown",
            name="interruption_type",
        ),
        nullable=False,
    )
    severity = Column(
        Enum("low", "medium", "high", name="severity"),
        nullable=False,
    )
    description = Column(String(1000), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)

    focus_session = relationship("FocusSessionSQLAlchemy", back_populates="interruptions")


class BehaviorSignalSQLAlchemy(Base):
    """SQLAlchemy model for BehaviorSignal entity."""

    __tablename__ = "behavior_signals"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    signal_type = Column(
        Enum(
            "high_energy", "low_energy", "procrastination_risk", "flow_tendency",
            "fatigue_risk", "consistency", name="signal_type",
        ),
        nullable=False,
    )
    score = Column(Integer, nullable=False)
    metadata_json = Column(String(2000), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)

    user = relationship("UserSQLAlchemy", backref="behavior_signals")