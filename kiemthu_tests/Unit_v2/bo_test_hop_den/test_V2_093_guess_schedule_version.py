"""V2-093 (guess_schedule_version) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): event.current_schedule.version
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event.current_schedule
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.schedule.domain.release import guess_schedule_version

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_event(version):
    schedule = None if version is None else SimpleNamespace(version=version)
    return SimpleNamespace(current_schedule=schedule)

def test_V2_093_BB_01_no_current_schedule_returns_0_1():
    assert guess_schedule_version(_make_event(None)) == "0.1"

def test_V2_093_BB_02_dot_separator_numeric_suffix():
    assert guess_schedule_version(_make_event("1.2")) == "1.3"

@pytest.mark.parametrize(
    ("current", "expected"),
    (
        ("1,4", "1,5"),
        ("v1-9", "v1-10"),
        ("rel_2", "rel_3"),
    ),
    ids=["V2-093-BB-03a", "V2-093-BB-03b", "V2-093-BB-03c"],
)
def test_V2_093_BB_03_other_separators_numeric_suffix(current, expected):
    assert guess_schedule_version(_make_event(current)) == expected

def test_V2_093_BB_04_separator_non_numeric_suffix():
    assert guess_schedule_version(_make_event("1.alpha")) == ""

@pytest.mark.xfail(
    strict=True,
    reason="NGHI LỖI: vòng lặp for separator không reset separator khi không có dấu phân cách, trả về '_6' thay vì '6'",
)
def test_V2_093_BB_05_pure_digits_without_separator():
    assert guess_schedule_version(_make_event("5")) == "6"

def test_V2_093_BB_06_non_numeric_without_separator():
    assert guess_schedule_version(_make_event("draft")) == ""

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_event_bva(version):
    return SimpleNamespace(current_schedule=SimpleNamespace(version=version))

def test_V2_093_BB_07_empty_version_string():
    assert guess_schedule_version(_make_event_bva("")) == ""

@pytest.mark.xfail(
    strict=True,
    reason="NGHI LỖI: version='0' không có dấu phân cách nên separator bị rò thành '_', trả về '_1' thay vì '1'",
)
def test_V2_093_BB_08_single_digit_zero_no_separator():
    assert guess_schedule_version(_make_event_bva("0")) == "1"

def test_V2_093_BB_09_empty_suffix_after_separator():
    assert guess_schedule_version(_make_event_bva("1.")) == ""

def test_V2_093_BB_10_zero_suffix_after_separator():
    assert guess_schedule_version(_make_event_bva("1.0")) == "1.1"

def test_V2_093_BB_11_carry_from_9_to_10():
    assert guess_schedule_version(_make_event_bva("0.9")) == "0.10"
