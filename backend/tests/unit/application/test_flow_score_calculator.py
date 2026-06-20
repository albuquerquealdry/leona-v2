"""Unit tests for FlowScoreCalculator."""

import pytest

from cortex.modules.user_intelligence.application.sprint2_use_cases import FlowScoreCalculator
from cortex.modules.user_intelligence.domain.value_objects import SignalType


def test_flow_score_max_values():
    """Test flow score with maximum positive inputs."""
    score = FlowScoreCalculator.calculate(
        energy_level=10,
        average_session_duration=60,
        interruptions_count=0,
        stress_level=1,
        consistency_score=100,
    )

    assert 0 <= score <= 100
    assert score >= 60


def test_flow_score_min_values():
    """Test flow score with minimum/negative inputs."""
    score = FlowScoreCalculator.calculate(
        energy_level=1,
        average_session_duration=0,
        interruptions_count=10,
        stress_level=10,
        consistency_score=0,
    )

    assert score == 0


def test_flow_score_boundary():
    """Test flow score never exceeds 100."""
    score = FlowScoreCalculator.calculate(
        energy_level=10,
        average_session_duration=120,
        interruptions_count=0,
        stress_level=1,
        consistency_score=100,
    )

    assert score <= 100


def test_flow_score_never_negative():
    """Test flow score never goes below 0."""
    score = FlowScoreCalculator.calculate(
        energy_level=1,
        average_session_duration=0,
        interruptions_count=20,
        stress_level=10,
        consistency_score=0,
    )

    assert score >= 0


def test_generate_signals_high_energy():
    """Test signal generation with high energy."""
    signals = FlowScoreCalculator.generate_signals(
        flow_score=80,
        energy_level=9,
        stress_level=3,
        interruptions_count=1,
        consistency_score=90,
    )

    assert SignalType.HIGH_ENERGY.value in signals
    assert SignalType.FLOW_TENDENCY.value in signals
    assert SignalType.CONSISTENCY.value in signals


def test_generate_signals_low_energy():
    """Test signal generation with low energy."""
    signals = FlowScoreCalculator.generate_signals(
        flow_score=30,
        energy_level=2,
        stress_level=8,
        interruptions_count=5,
        consistency_score=20,
    )

    assert SignalType.LOW_ENERGY.value in signals
    assert SignalType.FATIGUE_RISK.value in signals
    assert SignalType.PROCRASTINATION_RISK.value in signals


def test_generate_signals_empty():
    """Test signal generation with neutral values."""
    signals = FlowScoreCalculator.generate_signals(
        flow_score=50,
        energy_level=5,
        stress_level=5,
        interruptions_count=1,
        consistency_score=50,
    )

    assert len(signals) == 0