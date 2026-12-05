"""V2-377 (cfp_deadlines) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `submission_types_by_deadline(event)`, `event.cfp.deadline`, `event.tz` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from datetime import datetime, timedelta, timezone
from types import SimpleNamespace

from pretalx.submission.domain import cfp as cfp_mod
from pretalx.submission.domain.cfp import cfp_deadlines


TZ_PLUS7 = timezone(timedelta(hours=7))


def _make_event(deadline=None, tz=timezone.utc):
    return SimpleNamespace(tz=tz, cfp=SimpleNamespace(deadline=deadline))


def test_V2_377_BB_01_no_cfp_deadline_no_type_deadlines(monkeypatch):
    event = _make_event(deadline=None, tz=timezone.utc)
    monkeypatch.setattr(cfp_mod, "submission_types_by_deadline", lambda e: {})
    assert cfp_deadlines(event) == []


def test_V2_377_BB_02_only_cfp_deadline_converted_to_event_tz(monkeypatch):
    dt_utc = datetime(2026, 6, 1, 12, 0, 0, tzinfo=timezone.utc)
    event = _make_event(deadline=dt_utc, tz=TZ_PLUS7)
    monkeypatch.setattr(cfp_mod, "submission_types_by_deadline", lambda e: {})

    result = cfp_deadlines(event)
    assert result == [(datetime(2026, 6, 1, 19, 0, 0, tzinfo=TZ_PLUS7), None)]
    assert result[0][0].tzinfo == TZ_PLUS7


def test_V2_377_BB_03_only_submission_type_deadlines(monkeypatch):
    dt1 = datetime(2026, 5, 10, 8, 0, 0, tzinfo=timezone.utc)
    st1 = SimpleNamespace(name="Talk")
    st2 = SimpleNamespace(name="Workshop")
    event = _make_event(deadline=None, tz=TZ_PLUS7)
    monkeypatch.setattr(
        cfp_mod, "submission_types_by_deadline", lambda e: {dt1: [st1, st2]}
    )

    result = cfp_deadlines(event)
    expected_dt = dt1.astimezone(TZ_PLUS7)
    assert result == [(expected_dt, st1), (expected_dt, st2)]


def test_V2_377_BB_04_both_submission_type_and_cfp_deadlines(monkeypatch):
    dt1 = datetime(2026, 5, 10, 8, 0, 0, tzinfo=timezone.utc)
    dt_cfp = datetime(2026, 6, 1, 12, 0, 0, tzinfo=timezone.utc)
    st1 = SimpleNamespace(name="Talk")
    event = _make_event(deadline=dt_cfp, tz=TZ_PLUS7)
    monkeypatch.setattr(cfp_mod, "submission_types_by_deadline", lambda e: {dt1: [st1]})

    result = cfp_deadlines(event)
    assert result == [
        (dt1.astimezone(TZ_PLUS7), st1),
        (dt_cfp.astimezone(TZ_PLUS7), None),
    ]
