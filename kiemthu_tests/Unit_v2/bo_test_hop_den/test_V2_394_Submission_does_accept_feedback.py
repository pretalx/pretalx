"""V2-394 (Submission.does_accept_feedback) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.slot.start
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.slot
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from datetime import datetime, timezone
from types import SimpleNamespace
from pretalx.submission.models import submission as submission_mod
from pretalx.submission.models.submission import Submission

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
