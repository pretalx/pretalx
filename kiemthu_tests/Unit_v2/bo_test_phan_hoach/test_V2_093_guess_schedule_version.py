"""V2-093 (guess_schedule_version) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `event.current_schedule.version`, `event.current_schedule` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-093 (guess_schedule_version) — Bộ test Hộp đen (Phân hoạch)
from types import SimpleNamespace

import pytest

from pretalx.schedule.domain.release import guess_schedule_version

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
