"""Sprint 2 use cases for Flow & Behavior Intelligence."""

from datetime import datetime
from typing import List, Optional
from collections import Counter
import uuid

from cortex.core.exceptions import ValidationError
from cortex.modules.user_intelligence.application.dto import (
    EndFocusSessionDTO,
    FlowScoreResponseDTO,
    FocusSessionResponseDTO,
    InsightsResponseDTO,
    InterruptionResponseDTO,
    RegisterInterruptionDTO,
    StartFocusSessionDTO,
)
from cortex.modules.user_intelligence.domain.entities import (
    BehaviorSignal,
    FocusSession,
    Interruption,
)
from cortex.modules.user_intelligence.domain.repositories import (
    BehaviorSignalRepository,
    DailyCheckInRepository,
    FocusSessionRepository,
    InterruptionRepository,
    UserRepository,
)
from cortex.modules.user_intelligence.domain.value_objects import (
    BehaviorSignalCreatedEvent,
    FlowScoreCalculatedEvent,
    FocusSessionEndedEvent,
    FocusSessionStartedEvent,
    InterruptionRegisteredEvent,
    InterruptionType,
    SessionStatus,
    SessionType,
    Severity,
    SignalType,
)


class StartFocusSessionUseCase:
    """Use case for starting a focus session."""

    def __init__(
        self,
        user_repository: UserRepository,
        session_repository: FocusSessionRepository,
    ):
        self.user_repository = user_repository
        self.session_repository = session_repository

    async def execute(self, dto: StartFocusSessionDTO) -> FocusSessionResponseDTO:
        """Execute focus session start."""
        user = await self.user_repository.find_by_id(dto.user_id)
        if not user:
            raise ValidationError(f"User {dto.user_id} not found")

        session = FocusSession(
            id=str(uuid.uuid4()),
            user_id=dto.user_id,
            task_description=dto.task_description,
            session_type=SessionType(dto.session_type),
            started_at=datetime.utcnow(),
            status=SessionStatus.ACTIVE,
        )

        session.validate()

        saved_session = await self.session_repository.save(session)

        event = FocusSessionStartedEvent(
            session_id=saved_session.id,
            user_id=saved_session.user_id,
            task_description=saved_session.task_description,
            session_type=saved_session.session_type,
            started_at=saved_session.started_at.isoformat(),
            occurred_at=datetime.utcnow().isoformat(),
        )

        return FocusSessionResponseDTO(
            id=saved_session.id,
            user_id=saved_session.user_id,
            task_description=saved_session.task_description,
            session_type=saved_session.session_type.value,
            started_at=saved_session.started_at,
            status=saved_session.status.value,
            ended_at=saved_session.ended_at,
            duration_minutes=saved_session.duration_minutes,
            created_at=saved_session.created_at,
        )


class EndFocusSessionUseCase:
    """Use case for ending a focus session."""

    def __init__(self, session_repository: FocusSessionRepository):
        self.session_repository = session_repository

    async def execute(self, dto: EndFocusSessionDTO) -> FocusSessionResponseDTO:
        """Execute focus session end."""
        session = await self.session_repository.find_by_id(dto.session_id)
        if not session:
            raise ValidationError(f"Focus session {dto.session_id} not found")

        ended_at = dto.ended_at or datetime.utcnow()
        session.finish(ended_at)

        saved_session = await self.session_repository.save(session)

        event = FocusSessionEndedEvent(
            session_id=saved_session.id,
            user_id=saved_session.user_id,
            duration_minutes=saved_session.duration_minutes,
            ended_at=saved_session.ended_at.isoformat(),
            occurred_at=datetime.utcnow().isoformat(),
        )

        return FocusSessionResponseDTO(
            id=saved_session.id,
            user_id=saved_session.user_id,
            task_description=saved_session.task_description,
            session_type=saved_session.session_type.value,
            started_at=saved_session.started_at,
            status=saved_session.status.value,
            ended_at=saved_session.ended_at,
            duration_minutes=saved_session.duration_minutes,
            created_at=saved_session.created_at,
        )


class RegisterInterruptionUseCase:
    """Use case for registering an interruption."""

    def __init__(
        self,
        session_repository: FocusSessionRepository,
        interruption_repository: InterruptionRepository,
    ):
        self.session_repository = session_repository
        self.interruption_repository = interruption_repository

    async def execute(self, dto: RegisterInterruptionDTO) -> InterruptionResponseDTO:
        """Execute interruption registration."""
        session = await self.session_repository.find_by_id(dto.focus_session_id)
        if not session:
            raise ValidationError(f"Focus session {dto.focus_session_id} not found")

        interruption = Interruption(
            id=str(uuid.uuid4()),
            focus_session_id=dto.focus_session_id,
            type=InterruptionType(dto.type),
            severity=Severity(dto.severity),
            description=dto.description,
        )

        interruption.validate()

        saved_interruption = await self.interruption_repository.save(interruption)

        event = InterruptionRegisteredEvent(
            interruption_id=saved_interruption.id,
            focus_session_id=saved_interruption.focus_session_id,
            type=saved_interruption.type,
            severity=saved_interruption.severity,
            description=saved_interruption.description,
            occurred_at=datetime.utcnow().isoformat(),
        )

        return InterruptionResponseDTO(
            id=saved_interruption.id,
            focus_session_id=saved_interruption.focus_session_id,
            type=saved_interruption.type.value,
            severity=saved_interruption.severity.value,
            description=saved_interruption.description,
            created_at=saved_interruption.created_at,
        )


class FlowScoreCalculator:
    """Service for calculating flow score using heuristics.

    This is an initial heuristic-based calculation.
    Formula:
        + energy_level (scaled to 0-40)
        + average_session_duration (scaled to 0-20)
        - interruptions_count (scaled to 0-20 penalty)
        - stress_level (scaled to 0-10 penalty)
        + consistency_score (scaled to 0-10)
    Normalized to 0-100.
    """

    @staticmethod
    def calculate(
        energy_level: int,
        average_session_duration: float,
        interruptions_count: int,
        stress_level: int,
        consistency_score: int,
    ) -> int:
        """Calculate flow score between 0 and 100.

        Args:
            energy_level: 1-10 from latest check-in.
            average_session_duration: Average minutes of completed sessions.
            interruptions_count: Number of interruptions in recent sessions.
            stress_level: 1-10 from latest check-in.
            consistency_score: 0-100 based on daily activity.

        Returns:
            Flow score normalized to 0-100.
        """
        energy_component = (energy_level / 10.0) * 40
        duration_component = min((average_session_duration / 60.0) * 20, 20)
        interruption_penalty = min((interruptions_count / 5.0) * 20, 20)
        stress_penalty = (stress_level / 10.0) * 10
        consistency_component = (consistency_score / 100.0) * 10

        raw_score = (
            energy_component
            + duration_component
            - interruption_penalty
            - stress_penalty
            + consistency_component
        )

        return max(0, min(100, int(raw_score)))

    @staticmethod
    def generate_signals(
        flow_score: int,
        energy_level: int,
        stress_level: int,
        interruptions_count: int,
        consistency_score: int,
    ) -> List[str]:
        """Generate behavior signals based on data.

        Args:
            flow_score: The calculated flow score.
            energy_level: 1-10 from latest check-in.
            stress_level: 1-10 from latest check-in.
            interruptions_count: Number of recent interruptions.
            consistency_score: 0-100 consistency score.

        Returns:
            List of signal type strings.
        """
        signals: List[str] = []

        if energy_level >= 7:
            signals.append(SignalType.HIGH_ENERGY.value)
        elif energy_level <= 3:
            signals.append(SignalType.LOW_ENERGY.value)

        if stress_level >= 7:
            signals.append(SignalType.FATIGUE_RISK.value)

        if flow_score >= 70:
            signals.append(SignalType.FLOW_TENDENCY.value)

        if interruptions_count >= 3:
            signals.append(SignalType.PROCRASTINATION_RISK.value)

        if consistency_score >= 80:
            signals.append(SignalType.CONSISTENCY.value)

        return signals


class CalculateFlowScoreUseCase:
    """Use case for calculating flow score."""

    def __init__(
        self,
        user_repository: UserRepository,
        check_in_repository: DailyCheckInRepository,
        session_repository: FocusSessionRepository,
        interruption_repository: InterruptionRepository,
        signal_repository: BehaviorSignalRepository,
    ):
        self.user_repository = user_repository
        self.check_in_repository = check_in_repository
        self.session_repository = session_repository
        self.interruption_repository = interruption_repository
        self.signal_repository = signal_repository

    async def execute(self, user_id: str) -> FlowScoreResponseDTO:
        """Execute flow score calculation."""
        user = await self.user_repository.find_by_id(user_id)
        if not user:
            raise ValidationError(f"User {user_id} not found")

        latest_check_in = await self.check_in_repository.find_latest_by_user_id(user_id)

        energy_level = 5
        stress_level = 5
        if latest_check_in:
            energy_level = int(latest_check_in.energy_level)
            stress_level = int(latest_check_in.stress_level)

        completed_sessions = await self.session_repository.find_completed_by_user_id(
            user_id, limit=10
        )

        if completed_sessions:
            durations = [
                s.duration_minutes for s in completed_sessions if s.duration_minutes
            ]
            avg_duration = sum(durations) / len(durations) if durations else 0
        else:
            avg_duration = 0

        session_ids = [s.id for s in completed_sessions]
        all_interruptions: List[Interruption] = []
        for sid in session_ids:
            interrs = await self.interruption_repository.find_by_session_id(sid)
            all_interruptions.extend(interrs)
        interruptions_count = len(all_interruptions)

        all_sessions = await self.session_repository.find_by_user_id(user_id, limit=30)
        unique_days = set()
        for s in all_sessions:
            unique_days.add(s.started_at.date())
        if len(all_sessions) > 0:
            consistency_score = min(int((len(unique_days) / 7.0) * 100), 100)
        else:
            consistency_score = 0

        flow_score = FlowScoreCalculator.calculate(
            energy_level=energy_level,
            average_session_duration=avg_duration,
            interruptions_count=interruptions_count,
            stress_level=stress_level,
            consistency_score=consistency_score,
        )

        signals = FlowScoreCalculator.generate_signals(
            flow_score=flow_score,
            energy_level=energy_level,
            stress_level=stress_level,
            interruptions_count=interruptions_count,
            consistency_score=consistency_score,
        )

        event = FlowScoreCalculatedEvent(
            user_id=user_id,
            flow_score=flow_score,
            signals=signals,
            occurred_at=datetime.utcnow().isoformat(),
        )

        return FlowScoreResponseDTO(
            flow_score=flow_score,
            signals=signals,
        )


class GetInsightsUseCase:
    """Use case for recovering behavioral insights."""

    def __init__(
        self,
        user_repository: UserRepository,
        session_repository: FocusSessionRepository,
        interruption_repository: InterruptionRepository,
    ):
        self.user_repository = user_repository
        self.session_repository = session_repository
        self.interruption_repository = interruption_repository

    async def execute(self, user_id: str) -> InsightsResponseDTO:
        """Execute insights recovery."""
        user = await self.user_repository.find_by_id(user_id)
        if not user:
            raise ValidationError(f"User {user_id} not found")

        completed_sessions = await self.session_repository.find_completed_by_user_id(
            user_id, limit=50
        )

        best_focus_hours: List[str] = []
        average_session_duration = 0
        if completed_sessions:
            hour_durations: dict = {}
            for s in completed_sessions:
                hour = s.started_at.hour
                if s.duration_minutes:
                    hour_durations.setdefault(hour, []).append(s.duration_minutes)

            avg_by_hour = {
                h: sum(ds) / len(ds) for h, ds in hour_durations.items()
            }
            sorted_hours = sorted(avg_by_hour.items(), key=lambda x: x[1], reverse=True)
            top_hours = sorted_hours[:3]
            for h, _ in top_hours:
                best_focus_hours.append(f"{h:02d}:00-{h + 1:02d}:00")

            durations = [s.duration_minutes for s in completed_sessions if s.duration_minutes]
            average_session_duration = int(sum(durations) / len(durations)) if durations else 0

        all_sessions = await self.session_repository.find_by_user_id(user_id, limit=50)
        session_ids = [s.id for s in all_sessions]
        all_interruptions: List[Interruption] = []
        for sid in session_ids:
            interrs = await self.interruption_repository.find_by_session_id(sid)
            all_interruptions.extend(interrs)

        interruption_counter = Counter(i.type.value for i in all_interruptions)
        top_interruptions = [t for t, _ in interruption_counter.most_common(5)]

        unique_days = set()
        for s in all_sessions:
            unique_days.add(s.started_at.date())
        if len(all_sessions) > 0:
            consistency_score = min(int((len(unique_days) / 7.0) * 100), 100)
        else:
            consistency_score = 0

        return InsightsResponseDTO(
            best_focus_hours=best_focus_hours,
            average_session_duration=average_session_duration,
            top_interruptions=top_interruptions,
            consistency_score=consistency_score,
        )