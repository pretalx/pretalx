"""V2-357 (SubmissionStats.raw_submission_timeline_data) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.submissions`, Tập bản ghi `ActivityLog` khớp (số ngày khác nhau theo `event.tz`), `self.request.event.tz` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-357 (SubmissionStats.raw_submission_timeline_data) — Bộ test Phân hoạch
from datetime import datetime, timezone
from types import SimpleNamespace
from zoneinfo import ZoneInfo
import pytest
from pretalx.orga.views import submission as submission_views
from pretalx.orga.views.submission import SubmissionStats


pytestmark = pytest.mark.unit


def _setup_stubs(monkeypatch, logs):
    captured = {}
    fake_ct = SimpleNamespace(pk=99)
    monkeypatch.setattr(
        submission_views.ContentType.objects,
        "get_for_model",
        lambda model: fake_ct,
    )

    def fake_filter(**kwargs):
        captured.update(kwargs)
        return list(logs)

    monkeypatch.setattr(submission_views.ActivityLog.objects, "filter", fake_filter)
    return captured, fake_ct


def _eval_timeline(submissions, tz=timezone.utc):
    event = SimpleNamespace(tz=tz)
    view = SimpleNamespace(
        submissions=submissions,
        request=SimpleNamespace(event=event),
    )
    return SubmissionStats.raw_submission_timeline_data.__get__(view, SubmissionStats), event


def test_V2_357_BB_01(monkeypatch):
    captured, fake_ct = _setup_stubs(monkeypatch, logs=[])
    result, event = _eval_timeline(submissions=[])

    assert result is None
    assert captured["event"] is event
    assert captured["action_type"] == "pretalx.submission.create"
    assert captured["content_type"] is fake_ct
    assert captured["object_id__in"] == []


def test_V2_357_BB_02(monkeypatch):
    logs = [
        SimpleNamespace(timestamp=datetime(2026, 5, 1, 8, 0, tzinfo=timezone.utc)),
        SimpleNamespace(timestamp=datetime(2026, 5, 1, 18, 0, tzinfo=timezone.utc)),
    ]
    captured, _ = _setup_stubs(monkeypatch, logs=logs)
    result, _ = _eval_timeline(
        submissions=[SimpleNamespace(id=1), SimpleNamespace(id=2)]
    )

    assert result is None
    assert captured["object_id__in"] == [1, 2]


def test_V2_357_BB_03(monkeypatch):
    logs = [
        SimpleNamespace(timestamp=datetime(2026, 5, 3, 10, 0, tzinfo=timezone.utc)),
        SimpleNamespace(timestamp=datetime(2026, 5, 1, 9, 0, tzinfo=timezone.utc)),
        SimpleNamespace(timestamp=datetime(2026, 5, 1, 12, 0, tzinfo=timezone.utc)),
    ]
    _setup_stubs(monkeypatch, logs=logs)
    result, _ = _eval_timeline(
        submissions=[SimpleNamespace(id=1), SimpleNamespace(id=2), SimpleNamespace(id=3)]
    )

    assert result == [
        {"x": "2026-05-01", "y": 2},
        {"x": "2026-05-02", "y": 0},
        {"x": "2026-05-03", "y": 1},
    ]


def test_V2_357_BB_04(monkeypatch):
    logs = [
        SimpleNamespace(timestamp=datetime(2026, 5, 1, 10, 0, tzinfo=timezone.utc)),
        SimpleNamespace(timestamp=datetime(2026, 5, 1, 20, 0, tzinfo=timezone.utc)),
    ]
    _setup_stubs(monkeypatch, logs=logs)
    result, _ = _eval_timeline(
        submissions=[SimpleNamespace(id=1), SimpleNamespace(id=2)],
        tz=ZoneInfo("Asia/Ho_Chi_Minh"),
    )

    assert result == [
        {"x": "2026-05-01", "y": 1},
        {"x": "2026-05-02", "y": 1},
    ]
