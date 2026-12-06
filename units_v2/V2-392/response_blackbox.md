# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-392` (`Submission.integer_uuid`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_392_Submission_integer_uuid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Độ dài code | Độ dài chuỗi (bước nhảy 1 ký tự) | 6 ký tự | 0, 1 (không thể < 0); 5, 6, 7 |
| Giá trị mỗi ký tự (chỉ số) | Số nguyên (bước nhảy 1) | 16 (ký tự 'S') | 'A'=0 (min), 'B'=1, '6'=32, '0'=33 (max) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Ký tự trong code.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Ký tự trong code | P1: thuộc bảng mã 34 ký tự (A..Z trừ I, O + 3, 7, 8, 9, 1, 2, 4, 5, 6, 0) | P2: ký tự ngoài bảng mã (chữ thường, 'I', 'O') |
| Độ dài code | P1: 6 ký tự (chuẩn); P2: từ 0 đến 5 ký tự | P3: từ 7 ký tự trở lên (vượt giới hạn int32) |
| Giá trị mỗi ký tự (chỉ số) | P1: từ 'A' (0) đến '0' (33) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-392-BB-01` | Phân hoạch | ký tự: P1; độ dài: P1; giá trị ký tự: P1 | - | code='ABCDEF' | 1*34^4+2*34^3+3*34^2+4*34+5 = 1336336+78608+3468+136+5 = 1418553 | Đúng như kết quả mong đợi | **Pass** |
| `V2-392-BB-02` | Phân hoạch | ký tự: P1; độ dài: P2 | - | code='BA' | 34 (1*34 + 0) | Đúng như kết quả mong đợi | **Pass** |
| `V2-392-BB-03` | Phân hoạch | ký tự: P2 | - | code='abcdef' | Raise KeyError('a') [NGHI LỖI: không xử lý ký tự ngoài charset] | Fail (NGHI LỖI: không xử lý ký tự ngoài charset (KeyError)) | **Fail** |
| `V2-392-BB-04` | Phân hoạch | độ dài: P3 | - | code='BAAAAAAA' (8 ký tự) | 34**7 = 52523350144 > 2**31-1 [NGHI LỖI: vượt giới hạn int32 Engelsystem] | Fail (NGHI LỖI: vượt giới hạn int32 Engelsystem) | **Fail** |
| `V2-392-BB-05` | Biên | giá trị ký tự: min 'A'=0 | - | code='AAAAAA' | 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-392-BB-06` | Biên | giá trị ký tự: max '0'=33 | - | code='000000' | 34**6-1 = 1544804415 (< 2**31-1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-392-BB-07` | Biên | độ dài: len=0 (P2) | - | code='' | 0 (trùng với 'AAAAAA') [NGHI LỖI: không duy nhất với code rỗng/khác độ dài] | Fail (NGHI LỖI: không duy nhất với code rỗng/khác độ dài) | **Fail** |
| `V2-392-BB-08` | Cận biên | giá trị ký tự: min+1 | - | code='AAAAAB' | 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-392-BB-09` | Cận biên | giá trị ký tự: max-1 | - | code='000006' | 1544804414 | Đúng như kết quả mong đợi | **Pass** |
| `V2-392-BB-10` | Cận biên | độ dài: len=7 (P3) | - | code='0000000' | 34**7-1 = 52523350143 > 2**31-1 [NGHI LỖI: vượt giới hạn int32 Engelsystem] | Fail (NGHI LỖI: vượt giới hạn int32 Engelsystem) | **Fail** |
| `V2-392-BB-11` | Cận biên | độ dài: len=5 (P2) | - | code='BAAAA' | 34**4 = 1336336 | Đúng như kết quả mong đợi | **Pass** |
| `V2-392-BB-12` | Cận biên | độ dài: len=1 (0 + 1) | - | code='S' | 16 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_392_Submission_integer_uuid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_392_Submission_integer_uuid.py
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
```
