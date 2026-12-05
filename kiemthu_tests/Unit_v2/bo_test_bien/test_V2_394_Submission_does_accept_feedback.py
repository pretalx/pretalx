from datetime import datetime, timezone
from types import SimpleNamespace

from pretalx.submission.models import submission as submission_mod
from pretalx.submission.models.submission import Submission

FIXED_NOW = datetime(2026, 6, 1, 12, 0, 0, tzinfo=timezone.utc)


def test_V2_394_BB_05_boundary_start_equals_now(monkeypatch):
    monkeypatch.setattr(submission_mod, "now", lambda: FIXED_NOW)
    sub = SimpleNamespace(slot=SimpleNamespace(start=FIXED_NOW))
    assert Submission.does_accept_feedback.func(sub) is False


def test_V2_394_BB_06_near_boundary_start_minus_1_second(monkeypatch):
    monkeypatch.setattr(submission_mod, "now", lambda: FIXED_NOW)
    sub = SimpleNamespace(
        slot=SimpleNamespace(start=datetime(2026, 6, 1, 11, 59, 59, tzinfo=timezone.utc))
    )
    assert Submission.does_accept_feedback.func(sub) is True


def test_V2_394_BB_07_near_boundary_start_plus_1_second(monkeypatch):
    monkeypatch.setattr(submission_mod, "now", lambda: FIXED_NOW)
    sub = SimpleNamespace(
        slot=SimpleNamespace(start=datetime(2026, 6, 1, 12, 0, 1, tzinfo=timezone.utc))
    )
    assert Submission.does_accept_feedback.func(sub) is False
