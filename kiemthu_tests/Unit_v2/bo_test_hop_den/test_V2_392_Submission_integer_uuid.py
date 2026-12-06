"""V2-392 (Submission.integer_uuid) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): độ dài code, giá trị mỗi ký tự (chỉ số)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): ký tự trong code
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.submission.models import Submission


def _make_submission(code):
    sub = object.__new__(Submission)
    sub._state = SimpleNamespace(adding=True)
    sub.code = code
    sub.title = ""
    sub.state = "submitted"
    return sub


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


@pytest.mark.parametrize(
    "code, expected",
    [("ABCDEF", 1418553), ("BA", 34)],
    ids=["V2-392-BB-01", "V2-392-BB-02"],
)
def test_integer_uuid(code, expected):
    assert _make_submission(code).integer_uuid == expected


# NGHI LỖI: không xử lý ký tự ngoài charset (KeyError)
def test_V2_392_BB_03():
    assert isinstance(_make_submission("abcdef").integer_uuid, int)


# NGHI LỖI: vượt giới hạn int32 Engelsystem
@pytest.mark.parametrize("code", ["BAAAAAAA"], ids=["V2-392-BB-04"])
def test_integer_uuid_overflow_8(code):
    assert _make_submission(code).integer_uuid <= 2**31 - 1


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


@pytest.mark.parametrize(
    "code, expected",
    [
        ("AAAAAA", 0),
        ("000000", 34**6 - 1),
        ("AAAAAB", 1),
        ("000006", 1544804414),
        ("BAAAA", 1336336),
        ("S", 16),
    ],
    ids=[
        "V2-392-BB-05",
        "V2-392-BB-06",
        "V2-392-BB-08",
        "V2-392-BB-09",
        "V2-392-BB-11",
        "V2-392-BB-12",
    ],
)
def test_integer_uuid_bva(code, expected):
    assert _make_submission(code).integer_uuid == expected


# NGHI LỖI: không duy nhất với code rỗng/khác độ dài
def test_V2_392_BB_07():
    assert _make_submission("").integer_uuid != _make_submission("AAAAAA").integer_uuid


# NGHI LỖI: vượt giới hạn int32 Engelsystem
def test_V2_392_BB_10():
    assert _make_submission("0000000").integer_uuid <= 2**31 - 1
