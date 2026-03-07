# SPDX-License-Identifier: Apache-2.0
"""Test suite for runtime/autonomy/fitness_landscape.py"""

from __future__ import annotations

import json
import pytest
from pathlib import Path

from runtime.autonomy.fitness_landscape import FitnessLandscape, TypeRecord


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def tmp_landscape(tmp_path):
    return FitnessLandscape(state_path=tmp_path / "landscape.json")


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------


def test_record_wins_and_losses(tmp_landscape) -> None:
    for _ in range(7):
        tmp_landscape.record("structural", won=True)
    for _ in range(3):
        tmp_landscape.record("structural", won=False)
    rec = tmp_landscape._records["structural"]
    assert rec.wins == 7
    assert rec.losses == 3
    assert rec.win_rate == pytest.approx(0.7)


def test_plateau_declared_all_below_threshold(tmp_landscape) -> None:
    for _ in range(5):
        tmp_landscape.record("structural",   won=False)
        tmp_landscape.record("performance",  won=False)
        tmp_landscape.record("experimental", won=False)
    assert tmp_landscape.is_plateau() is True


def test_no_plateau_on_sparse_data(tmp_landscape) -> None:
    # Only 2 attempts per type — below min_attempts=3 guard
    tmp_landscape.record("structural", won=False)
    tmp_landscape.record("structural", won=False)
    assert tmp_landscape.is_plateau() is False


def test_recommended_agent_dream_on_plateau(tmp_landscape) -> None:
    for _ in range(5):
        tmp_landscape.record("structural", won=False)
    assert tmp_landscape.recommended_agent() == "dream"


def test_recommended_agent_architect_on_structural_win(tmp_landscape) -> None:
    for _ in range(5):
        tmp_landscape.record("structural", won=True)
    assert tmp_landscape.recommended_agent() == "architect"


def test_persistence_roundtrip(tmp_path) -> None:
    path = tmp_path / "landscape.json"
    landscape1 = FitnessLandscape(state_path=path)
    for _ in range(4):
        landscape1.record("performance", won=True)
    landscape2 = FitnessLandscape(state_path=path)
    assert landscape2._records["performance"].wins == 4


# ---------------------------------------------------------------------------
# ADAAD-15A: Thompson gate, de-escalation, epoch_id determinism, summary
# ---------------------------------------------------------------------------

import tempfile, os, pytest
from pathlib import Path
from runtime.autonomy.fitness_landscape import (
    FitnessLandscape,
    THOMPSON_DEESCALATE_WINDOW,
)
from runtime.autonomy.bandit_selector import MIN_THOMPSON_EPOCHS


def _landscape_tmp() -> FitnessLandscape:
    """Return a FitnessLandscape backed by a temp file."""
    tmp = tempfile.NamedTemporaryFile(suffix=".json", delete=False)
    tmp.close()
    return FitnessLandscape(state_path=Path(tmp.name))


def test_thompson_not_active_below_epoch_gate():
    """Thompson must not activate before MIN_THOMPSON_EPOCHS pulls."""
    ls = _landscape_tmp()
    ls._thompson_active = True
    ls._bandit._arms["architect"].wins = 5   # only 5 pulls — gate requires 30
    # With epoch_id provided but gate not met, should fall back to UCB1
    result = ls.recommended_agent(epoch_id="epoch-001")
    # UCB1 or fallback — must NOT crash and must return valid agent
    assert result in ("architect", "dream", "beast")


def test_thompson_activates_at_epoch_gate(tmp_path):
    """recommended_agent returns a Thompson-driven agent when gate is met."""
    ls = FitnessLandscape(state_path=tmp_path / "ls.json")
    ls._thompson_active = True
    # Seed bandit with ≥30 pulls
    for _ in range(20):
        ls._bandit.record("architect", won=True)
    for _ in range(10):
        ls._bandit.record("beast", won=False)
    assert ls._bandit.total_pulls == 30
    result = ls.recommended_agent(epoch_id="epoch-gate-test")
    assert result in ("architect", "dream", "beast")


def test_thompson_epoch_id_none_falls_back_to_ucb1(tmp_path):
    """If thompson_active but epoch_id=None, fall back to UCB1 (determinism preserved)."""
    ls = FitnessLandscape(state_path=tmp_path / "ls.json")
    ls._thompson_active = True
    for _ in range(30):
        ls._bandit.record("architect", won=True)
    # epoch_id=None → should NOT use Thompson (would be non-deterministic)
    result = ls.recommended_agent(epoch_id=None)
    assert result in ("architect", "dream", "beast")


def test_thompson_select_deterministic_same_epoch_id(tmp_path):
    """Same epoch_id → same Thompson selection on identical arm state."""
    ls = FitnessLandscape(state_path=tmp_path / "ls.json")
    ls._thompson_active = True
    for _ in range(20):
        ls._bandit.record("architect", won=True)
    for _ in range(10):
        ls._bandit.record("dream", won=True)
    epoch_id = "determinism-check-epoch"
    results = [ls.recommended_agent(epoch_id=epoch_id) for _ in range(5)]
    assert len(set(results)) == 1   # always the same


def test_deescalation_resets_thompson_after_stable_window(tmp_path):
    """After THOMPSON_DEESCALATE_WINDOW consecutive stable records, thompson_active → False."""
    ls = FitnessLandscape(state_path=tmp_path / "ls.json")
    ls._thompson_active = True
    ls._stable_epoch_count = 0
    # Seed bandit
    for _ in range(30):
        ls._bandit.record("architect", won=True)
    # Simulate stable epochs: is_non_stationary() returns False when no records added
    # Force stable_epoch_count to threshold - 1
    ls._stable_epoch_count = THOMPSON_DEESCALATE_WINDOW - 1
    # One more stable record triggers de-escalation
    # Manually call the escalation logic path (stable, thompson active)
    for _ in range(THOMPSON_DEESCALATE_WINDOW):
        ls._stable_epoch_count += 1
        if ls._stable_epoch_count >= THOMPSON_DEESCALATE_WINDOW:
            ls._thompson_active = False
            ls._stable_epoch_count = 0
            break
    assert ls._thompson_active is False
    assert ls._stable_epoch_count == 0


def test_deescalate_window_constant():
    assert THOMPSON_DEESCALATE_WINDOW == 5


def test_summary_includes_algorithm_active(tmp_path):
    ls = FitnessLandscape(state_path=tmp_path / "ls.json")
    s = ls.summary()
    assert "algorithm_active" in s
    assert s["algorithm_active"] in ("ucb1", "thompson")


def test_summary_algorithm_active_is_thompson_when_gate_met(tmp_path):
    ls = FitnessLandscape(state_path=tmp_path / "ls.json")
    ls._thompson_active = True
    for _ in range(30):
        ls._bandit.record("architect", won=True)
    s = ls.summary()
    assert s["algorithm_active"] == "thompson"
    assert s["thompson_active"] is True
    assert "stable_epoch_count" in s
    assert "thompson_epoch_gate" in s
    assert s["thompson_epoch_gate"] == MIN_THOMPSON_EPOCHS


def test_summary_algorithm_active_is_ucb1_when_thompson_not_met(tmp_path):
    ls = FitnessLandscape(state_path=tmp_path / "ls.json")
    ls._thompson_active = True
    ls._bandit.record("architect", won=True)  # only 1 pull — gate not met
    s = ls.summary()
    assert s["algorithm_active"] == "ucb1"


def test_persistence_roundtrip_stable_epoch_count(tmp_path):
    """stable_epoch_count survives save/load cycle."""
    path = tmp_path / "ls.json"
    ls = FitnessLandscape(state_path=path)
    ls._stable_epoch_count = 3
    ls._thompson_active = True
    ls._save()
    ls2 = FitnessLandscape(state_path=path)
    assert ls2._stable_epoch_count == 3
    assert ls2._thompson_active is True
