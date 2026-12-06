"""V2-357 (SubmissionStats.raw_submission_timeline_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh (OFAT):
    * Danh sách bài nộp (self.submissions): Số lượng phần tử (ε = 1), nom = 3 bài nộp, biên = 0 (không thể < 0), 1
    * Số ngày khác nhau của nhật ký (ActivityLog): Số lượng phần tử (ε = 1), nom = 3 ngày, biên = 0, 1, 2
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên):
    * Múi giờ sự kiện (self.request.event.tz): nom = UTC
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from datetime import datetime, timezone
from types import SimpleNamespace
from zoneinfo import ZoneInfo
import pytest
from pretalx.orga.views import submission as submission_views
from pretalx.orga.views.submission import SubmissionStats

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _run_with_logs(monkeypatch, logs, submissions):
    monkeypatch.setattr(
        submission_views.ContentType.objects,
        "get_for_model",
        lambda model: SimpleNamespace(pk=1),
    )
    monkeypatch.setattr(
        submission_views.ActivityLog.objects,
        "filter",
        lambda **kwargs: list(logs),
    )
    view = SimpleNamespace(
        submissions=submissions,
        request=SimpleNamespace(event=SimpleNamespace(tz=timezone.utc)),
    )
    return SubmissionStats.raw_submission_timeline_data.__get__(view, SubmissionStats)

def test_V2_357_BVA_01(monkeypatch):
    assert _run_with_logs(monkeypatch, logs=[], submissions=[SimpleNamespace(id=1)]) is None

def test_V2_357_BVA_02(monkeypatch):
    logs = [SimpleNamespace(timestamp=datetime(2026, 5, 10, 12, 0, 0, tzinfo=timezone.utc))]
    assert _run_with_logs(monkeypatch, logs=logs, submissions=[SimpleNamespace(id=1)]) is None

def test_V2_357_BVA_03(monkeypatch):
    logs = [
        SimpleNamespace(timestamp=datetime(2026, 5, 10, 12, 0, 0, tzinfo=timezone.utc)),
        SimpleNamespace(timestamp=datetime(2026, 5, 11, 12, 0, 0, tzinfo=timezone.utc)),
    ]
    res = _run_with_logs(
        monkeypatch,
        logs=logs,
        submissions=[SimpleNamespace(id=1), SimpleNamespace(id=2)],
    )
    assert res == [
        {"x": "2026-05-10", "y": 1},
        {"x": "2026-05-11", "y": 1},
    ]

def test_V2_357_BVA_04(monkeypatch):
    logs = [
        SimpleNamespace(timestamp=datetime(2026, 5, 10, 23, 59, 59, tzinfo=timezone.utc)),
        SimpleNamespace(timestamp=datetime(2026, 5, 11, 0, 0, 0, tzinfo=timezone.utc)),
    ]
    res = _run_with_logs(
        monkeypatch,
        logs=logs,
        submissions=[SimpleNamespace(id=1), SimpleNamespace(id=2)],
    )
    assert res == [
        {"x": "2026-05-10", "y": 1},
        {"x": "2026-05-11", "y": 1},
    ]

def test_V2_357_BVA_05_zero_submissions_boundary(monkeypatch):
    res = _run_with_logs(monkeypatch, logs=[], submissions=[])
    assert res is None

def test_V2_357_BVA_06_one_submission_near_boundary(monkeypatch):
    logs = [
        SimpleNamespace(timestamp=datetime(2026, 5, 1, 10, 0, 0, tzinfo=timezone.utc)),
        SimpleNamespace(timestamp=datetime(2026, 5, 3, 10, 0, 0, tzinfo=timezone.utc)),
    ]
    res = _run_with_logs(
        monkeypatch,
        logs=logs,
        submissions=[SimpleNamespace(id=1)],
    )
    assert res == [
        {"x": "2026-05-01", "y": 1},
        {"x": "2026-05-02", "y": 0},
        {"x": "2026-05-03", "y": 1},
    ]
