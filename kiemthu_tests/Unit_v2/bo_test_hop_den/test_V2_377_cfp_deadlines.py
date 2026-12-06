"""V2-377 (cfp_deadlines) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh (OFAT):
    * Danh sách hạn theo loại bài nộp (submission_types_by_deadline(event)): Số lượng phần tử (ε = 1), nom = 2 mốc hạn, biên = 0 (không thể < 0), 1, 2
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên):
    * Hạn nộp chung của sự kiện (event.cfp.deadline): nom = None
    * Múi giờ sự kiện (event.tz): nom = UTC
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from pretalx.submission.domain import cfp as cfp_mod
from pretalx.submission.domain.cfp import cfp_deadlines

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_377_BB_05_zero_submission_type_deadlines(monkeypatch):
    event = _make_event(deadline=None, tz=timezone.utc)
    monkeypatch.setattr(cfp_mod, "submission_types_by_deadline", lambda e: {})
    assert cfp_deadlines(event) == []

def test_V2_377_BB_06_one_submission_type_deadline(monkeypatch):
    dt1 = datetime(2026, 5, 1, 0, 0, 0, tzinfo=timezone.utc)
    st1 = SimpleNamespace(name="Talk")
    event = _make_event(deadline=None, tz=timezone.utc)
    monkeypatch.setattr(cfp_mod, "submission_types_by_deadline", lambda e: {dt1: [st1]})
    assert cfp_deadlines(event) == [(dt1, st1)]

def test_V2_377_BB_07_two_submission_type_deadlines(monkeypatch):
    dt1 = datetime(2026, 5, 1, 0, 0, 0, tzinfo=timezone.utc)
    dt2 = datetime(2026, 5, 2, 0, 0, 0, tzinfo=timezone.utc)
    st1 = SimpleNamespace(name="Talk")
    st2 = SimpleNamespace(name="Lightning")
    event = _make_event(deadline=None, tz=timezone.utc)
    monkeypatch.setattr(
        cfp_mod,
        "submission_types_by_deadline",
        lambda e: {dt1: [st1], dt2: [st2]},
    )
    assert cfp_deadlines(event) == [(dt1, st1), (dt2, st2)]
