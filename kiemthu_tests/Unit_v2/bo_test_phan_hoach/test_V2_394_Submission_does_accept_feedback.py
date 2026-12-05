"""V2-394 (Submission.does_accept_feedback) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.slot.start`, `self.slot` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from datetime import datetime, timezone
from types import SimpleNamespace

from pretalx.submission.models import submission as submission_mod
from pretalx.submission.models.submission import Submission

FIXED_NOW = datetime(2026, 6, 1, 12, 0, 0, tzinfo=timezone.utc)


def test_V2_394_BB_01_slot_is_none(monkeypatch):
    monkeypatch.setattr(submission_mod, "now", lambda: FIXED_NOW)
    sub = SimpleNamespace(slot=None)
    assert Submission.does_accept_feedback.func(sub) is False


def test_V2_394_BB_02_slot_start_is_none(monkeypatch):
    monkeypatch.setattr(submission_mod, "now", lambda: FIXED_NOW)
    sub = SimpleNamespace(slot=SimpleNamespace(start=None))
    assert Submission.does_accept_feedback.func(sub) is False


def test_V2_394_BB_03_slot_start_in_past(monkeypatch):
    monkeypatch.setattr(submission_mod, "now", lambda: FIXED_NOW)
    sub = SimpleNamespace(
        slot=SimpleNamespace(start=datetime(2026, 6, 1, 10, 0, 0, tzinfo=timezone.utc))
    )
    assert Submission.does_accept_feedback.func(sub) is True


def test_V2_394_BB_04_slot_start_in_future(monkeypatch):
    monkeypatch.setattr(submission_mod, "now", lambda: FIXED_NOW)
    sub = SimpleNamespace(
        slot=SimpleNamespace(start=datetime(2026, 6, 1, 14, 0, 0, tzinfo=timezone.utc))
    )
    assert Submission.does_accept_feedback.func(sub) is False
