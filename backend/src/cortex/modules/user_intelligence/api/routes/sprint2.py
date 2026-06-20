"""FastAPI routes for Sprint 2 - Flow & Behavior Intelligence."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from cortex.infrastructure.persistence.database import Database
from cortex.modules.user_intelligence.application.dto import (
    EndFocusSessionDTO,
    RegisterInterruptionDTO,
    StartFocusSessionDTO,
)
from cortex.modules.user_intelligence.application.sprint2_use_cases import (
    CalculateFlowScoreUseCase,
    EndFocusSessionUseCase,
    GetInsightsUseCase,
    RegisterInterruptionUseCase,
    StartFocusSessionUseCase,
)
from cortex.modules.user_intelligence.api.schemas import (
    EndFocusSessionRequest,
    FlowScoreResponse,
    FocusSessionResponse,
    InsightsResponse,
    RegisterInterruptionRequest,
    StartFocusSessionRequest,
)
from cortex.modules.user_intelligence.infrastructure.persistence.repositories import (
    SQLBehaviorSignalRepository,
    SQLDailyCheckInRepository,
    SQLFocusSessionRepository,
    SQLInterruptionRepository,
    SQLUserRepository,
)


router = APIRouter(tags=["flow-behavior"])


async def get_database() -> Database:
    """Dependency to get database instance."""
    from cortex.main import db
    return db


@router.post(
    "/users/{user_id}/focus-sessions",
    response_model=FocusSessionResponse,
    status_code=status.HTTP_201_CREATED,
)
async def start_focus_session(
    user_id: str,
    request: StartFocusSessionRequest,
    db: Database = Depends(get_database),
) -> FocusSessionResponse:
    """Start a new focus session."""
    async with db.get_session() as session:
        user_repo = SQLUserRepository(session)
        session_repo = SQLFocusSessionRepository(session)
        use_case = StartFocusSessionUseCase(user_repo, session_repo)

        dto = StartFocusSessionDTO(
            user_id=user_id,
            task_description=request.task_description,
            session_type=request.session_type,
        )

        try:
            result = await use_case.execute(dto)
            return FocusSessionResponse(
                id=result.id,
                user_id=result.user_id,
                task_description=result.task_description,
                session_type=result.session_type,
                started_at=result.started_at,
                status=result.status,
                ended_at=result.ended_at,
                duration_minutes=result.duration_minutes,
                created_at=result.created_at,
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(e),
            )


@router.post(
    "/focus-sessions/{session_id}/finish",
    response_model=FocusSessionResponse,
)
async def end_focus_session(
    session_id: str,
    request: EndFocusSessionRequest,
    db: Database = Depends(get_database),
) -> FocusSessionResponse:
    """End a focus session."""
    async with db.get_session() as session:
        session_repo = SQLFocusSessionRepository(session)
        use_case = EndFocusSessionUseCase(session_repo)

        dto = EndFocusSessionDTO(
            session_id=session_id,
            ended_at=request.ended_at,
        )

        try:
            result = await use_case.execute(dto)
            return FocusSessionResponse(
                id=result.id,
                user_id=result.user_id,
                task_description=result.task_description,
                session_type=result.session_type,
                started_at=result.started_at,
                status=result.status,
                ended_at=result.ended_at,
                duration_minutes=result.duration_minutes,
                created_at=result.created_at,
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(e),
            )


@router.post(
    "/focus-sessions/{session_id}/interruptions",
    response_model=None,
    status_code=status.HTTP_201_CREATED,
)
async def register_interruption(
    session_id: str,
    request: RegisterInterruptionRequest,
    db: Database = Depends(get_database),
) -> dict:
    """Register an interruption during a focus session."""
    async with db.get_session() as session:
        session_repo = SQLFocusSessionRepository(session)
        interruption_repo = SQLInterruptionRepository(session)
        use_case = RegisterInterruptionUseCase(session_repo, interruption_repo)

        dto = RegisterInterruptionDTO(
            focus_session_id=session_id,
            type=request.type,
            severity=request.severity,
            description=request.description,
        )

        try:
            result = await use_case.execute(dto)
            return {
                "id": result.id,
                "focus_session_id": result.focus_session_id,
                "type": result.type,
                "severity": result.severity,
                "description": result.description,
                "created_at": result.created_at,
            }
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(e),
            )


@router.get(
    "/users/{user_id}/flow-score",
    response_model=FlowScoreResponse,
)
async def get_flow_score(
    user_id: str,
    db: Database = Depends(get_database),
) -> FlowScoreResponse:
    """Calculate and return flow score for user."""
    async with db.get_session() as session:
        user_repo = SQLUserRepository(session)
        check_in_repo = SQLDailyCheckInRepository(session)
        session_repo = SQLFocusSessionRepository(session)
        interruption_repo = SQLInterruptionRepository(session)
        signal_repo = SQLBehaviorSignalRepository(session)
        use_case = CalculateFlowScoreUseCase(
            user_repo, check_in_repo, session_repo, interruption_repo, signal_repo
        )

        try:
            result = await use_case.execute(user_id)
            return FlowScoreResponse(
                flow_score=result.flow_score,
                signals=result.signals,
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(e),
            )


@router.get(
    "/users/{user_id}/insights",
    response_model=InsightsResponse,
)
async def get_insights(
    user_id: str,
    db: Database = Depends(get_database),
) -> InsightsResponse:
    """Get behavioral insights for user."""
    async with db.get_session() as session:
        user_repo = SQLUserRepository(session)
        session_repo = SQLFocusSessionRepository(session)
        interruption_repo = SQLInterruptionRepository(session)
        use_case = GetInsightsUseCase(
            user_repo, session_repo, interruption_repo
        )

        try:
            result = await use_case.execute(user_id)
            return InsightsResponse(
                best_focus_hours=result.best_focus_hours,
                average_session_duration=result.average_session_duration,
                top_interruptions=result.top_interruptions,
                consistency_score=result.consistency_score,
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(e),
            )