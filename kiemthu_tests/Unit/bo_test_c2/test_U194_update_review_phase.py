# U194 (update_review_phase) — Bộ test Hộp trắng (C2)
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
import pytest
from pretalx.submission.domain import review as review_domain


pytestmark = pytest.mark.unit


def test_update_review_phase_keeps_active_phase_when_within_window(monkeypatch):
    anchor = datetime(2026, 6, 1, 12, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(review_domain, "now", lambda: anchor)
    active_phase = SimpleNamespace(
        start=anchor - timedelta(hours=1),
        end=anchor + timedelta(hours=1),
        is_active=True,
        save=lambda: pytest.fail("should not save active phase"),
    )
    event = SimpleNamespace(
        active_review_phase=active_phase,
        review_phases=SimpleNamespace(all=lambda: [active_phase]),
    )

    result = review_domain.update_review_phase(event)

    assert result is active_phase


def test_update_review_phase_deactivates_expired_phase_and_activates_next(monkeypatch):
    anchor = datetime(2026, 6, 1, 12, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(review_domain, "now", lambda: anchor)
    activated = []
    monkeypatch.setattr(
        review_domain, "activate_review_phase", lambda p: activated.append(p)
    )

    saved = []
    expired_phase = SimpleNamespace(
        start=anchor - timedelta(days=2),
        end=anchor - timedelta(days=1),
        is_active=True,
        save=lambda: saved.append(True),
    )
    next_phase = SimpleNamespace(
        start=None,
        end=None,
        is_active=False,
    )
    event = SimpleNamespace(
        active_review_phase=expired_phase,
        review_phases=SimpleNamespace(all=lambda: [expired_phase, next_phase]),
    )

    result = review_domain.update_review_phase(event)

    assert expired_phase.is_active is False
    assert saved == [True]
    assert activated == [next_phase]
    assert result is next_phase


def test_update_review_phase_returns_none_when_no_active_or_matching_phase(monkeypatch):
    anchor = datetime(2026, 6, 1, 12, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(review_domain, "now", lambda: anchor)
    future_phase = SimpleNamespace(
        start=anchor + timedelta(days=1),
        end=anchor + timedelta(days=2),
    )
    event = SimpleNamespace(
        active_review_phase=None,
        review_phases=SimpleNamespace(all=lambda: [future_phase]),
    )

    result = review_domain.update_review_phase(event)

    assert result is None
