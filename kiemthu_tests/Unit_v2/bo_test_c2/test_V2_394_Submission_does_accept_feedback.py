from datetime import datetime, timezone
from types import SimpleNamespace

from pretalx.submission.models import submission as submission_mod
from pretalx.submission.models.submission import Submission

FIXED_NOW = datetime(2026, 6, 1, 12, 0, 0, tzinfo=timezone.utc)


def test_V2_394_C2_L600_true_slot_and_start_present(monkeypatch):
    """Phủ nhánh L600->L601 (Đúng): slot và slot.start đều khác None."""
    monkeypatch.setattr(submission_mod, "now", lambda: FIXED_NOW)
    sub_past = SimpleNamespace(
        slot=SimpleNamespace(start=datetime(2026, 6, 1, 11, 0, 0, tzinfo=timezone.utc))
    )
    sub_future = SimpleNamespace(
        slot=SimpleNamespace(start=datetime(2026, 6, 1, 13, 0, 0, tzinfo=timezone.utc))
    )

    assert Submission.does_accept_feedback.func(sub_past) is True
    assert Submission.does_accept_feedback.func(sub_future) is False


def test_V2_394_C2_L600_false_slot_or_start_missing(monkeypatch):
    """Phủ nhánh L600->L602 (Sai): slot là None hoặc slot.start là None."""
    monkeypatch.setattr(submission_mod, "now", lambda: FIXED_NOW)
    assert Submission.does_accept_feedback.func(SimpleNamespace(slot=None)) is False
    assert (
        Submission.does_accept_feedback.func(
            SimpleNamespace(slot=SimpleNamespace(start=None))
        )
        is False
    )
