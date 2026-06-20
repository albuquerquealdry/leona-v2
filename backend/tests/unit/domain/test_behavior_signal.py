"""Unit tests for Sprint 2 domain entities (BehaviorSignal, FlowScore)."""

import pytest
from cortex.core.exceptions import ValidationError
from cortex.modules.user_intelligence.domain.entities import BehaviorSignal, FlowScore
from cortex.modules.user_intelligence.domain.value_objects import SignalType


def test_behavior_signal_creation():
    """Test behavior signal creation."""
    signal = BehaviorSignal(
        id="test-id",
        user_id="user-id",
        signal_type=SignalType.HIGH_ENERGY,
        score=85.5,
    )

    assert signal.signal_type == SignalType.HIGH_ENERGY
    assert signal.score == 85.5


def test_behavior_signal_validate():
    """Test behavior signal validation."""
    signal = BehaviorSignal(
        id="test-id",
        user_id="user-id",
        signal_type=SignalType.FLOW_TENDENCY,
        score=90,
    )
    signal.validate()


def test_behavior_signal_invalid_score():
    """Test behavior signal with invalid score."""
    signal = BehaviorSignal(
        id="test-id",
        user_id="user-id",
        signal_type=SignalType.CONSISTENCY,
        score=150,
    )

    with pytest.raises(ValidationError):
        signal.validate()


def test_flow_score_creation():
    """Test flow score creation."""
    score = FlowScore(
        user_id="user-id",
        score=75,
        signals=["high_energy", "flow_tendency"],
    )

    assert score.score == 75
    assert len(score.signals) == 2


def test_flow_score_validate():
    """Test flow score validation."""
    score = FlowScore(
        user_id="user-id",
        score=50,
        signals=[],
    )
    score.validate()


def test_flow_score_invalid_score():
    """Test flow score with invalid score."""
    score = FlowScore(
        user_id="user-id",
        score=-5,
        signals=[],
    )

    with pytest.raises(ValidationError):
        score.validate()