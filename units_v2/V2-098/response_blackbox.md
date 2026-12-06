# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-098` (`Submission.signup_status`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_098_Submission_signup_status.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Sức chứa đăng ký tối đa (`self.effective_signup_capacity`) | Số nguyên (bước nhảy 1) | 10 | `0` (biên nhỏ nhất, không thể < 0), `1` (cận biên `0+1`) |
| Số lượt đăng ký đã xác nhận (`self.confirmed_signup_count`) | Số nguyên (bước nhảy 1) | 5 | với `capacity = 10`: `9` (`capacity-1`), `10` (`=capacity`), `11` (`capacity+1`); với `capacity = 0`: `0` (không thể < 0), `1` (`0+1`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trạng thái tính sẵn (`self._annotated_signup_status`), Cờ tính năng đăng ký (`self.event.get_feature_flag("attendee_signup")`), Yêu cầu đăng ký (`self.requires_signup`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Trạng thái tính sẵn (`self._annotated_signup_status`) | P1: có thuộc tính _annotated_signup_status (trả về trực tiếp, kể cả None); P2: không có thuộc tính | — |
| Cờ tính năng đăng ký (`self.event.get_feature_flag("attendee_signup")`) | P1: True; P2: False → None | — |
| Yêu cầu đăng ký (`self.requires_signup`) | P1: True; P2: False → None | — |
| Sức chứa đăng ký tối đa (`self.effective_signup_capacity`) | P1: None (không giới hạn → OPEN); P2: số nguyên >= 0 | — |
| Số lượt đăng ký đã xác nhận (`self.confirmed_signup_count`) | P1: < capacity → OPEN; P2: >= capacity → FULL | — |

## 3. Bảng Test Case Hộp đen hợp nhất (13 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-098-BB-01` | Phân hoạch | _annotated_signup_status: P1 (có giá trị FULL) | self._annotated_signup_status=SignupStatus.FULL | Submission.signup_status.func(self) | SignupStatus.FULL, không gọi get_feature_flag | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-02` | Phân hoạch | _annotated_signup_status: P1 (có giá trị None) | self._annotated_signup_status=None | Submission.signup_status.func(self) | None, không gọi get_feature_flag | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-03` | Phân hoạch | _annotated_signup_status: P2; attendee_signup: P2 (False) | get_feature_flag("attendee_signup")=False | Submission.signup_status.func(self) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-04` | Phân hoạch | _annotated_signup_status: P2; attendee_signup: P1; requires_signup: P2 (False) | attendee_signup=True, requires_signup=False | Submission.signup_status.func(self) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-05` | Phân hoạch | attendee_signup: P1; requires_signup: P1; capacity: P1 (None) | effective_signup_capacity=None, confirmed_signup_count=50 | Submission.signup_status.func(self) | SignupStatus.OPEN | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-06` | Phân hoạch | capacity: P2 (20); confirmed_signup_count: P1 (5 < 20) | effective_signup_capacity=20, confirmed_signup_count=5 | Submission.signup_status.func(self) | SignupStatus.OPEN | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-07` | Phân hoạch | capacity: P2 (20); confirmed_signup_count: P2 (25 >= 20) | effective_signup_capacity=20, confirmed_signup_count=25 | Submission.signup_status.func(self) | SignupStatus.FULL | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-08` | Cận biên | confirmed_signup_count == capacity - 1 (9, capacity=10, P1) | attendee_signup=True, requires_signup=True, effective_signup_capacity=10 | confirmed_signup_count=9 | SignupStatus.OPEN | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-09` | Biên | confirmed_signup_count == capacity (10, capacity=10, P2) | attendee_signup=True, requires_signup=True, effective_signup_capacity=10 | confirmed_signup_count=10 | SignupStatus.FULL | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-10` | Cận biên | confirmed_signup_count == capacity + 1 (11, capacity=10, P2) | attendee_signup=True, requires_signup=True, effective_signup_capacity=10 | confirmed_signup_count=11 | SignupStatus.FULL | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-11` | Biên | capacity == 0, confirmed_signup_count == 0 (biên 0, P2) | attendee_signup=True, requires_signup=True, effective_signup_capacity=0 | confirmed_signup_count=0 | SignupStatus.FULL | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-12` | Cận biên | capacity == 0, confirmed_signup_count == 1 (0 + 1, P2) | attendee_signup=True, requires_signup=True, effective_signup_capacity=0 | confirmed_signup_count=1 | SignupStatus.FULL | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-13` | Cận biên | capacity == 1 (0 + 1, P2), confirmed_signup_count == 0 | attendee_signup=True, requires_signup=True, effective_signup_capacity=1 | confirmed_signup_count=0 | SignupStatus.OPEN | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_098_Submission_signup_status.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_098_Submission_signup_status.py
"""V2-098 (Submission.signup_status) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.effective_signup_capacity, self.confirmed_signup_count
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self._annotated_signup_status, self.event.get_feature_flag("attendee_signup"), self.requires_signup
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.submission.enums import SignupStatus
from pretalx.submission.models.submission import Submission

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_sub(*, flag=True, requires_signup=True, capacity=None, confirmed=0, annotated=...):
    get_flag = MagicMock(return_value=flag)
    attrs = {
        "event": SimpleNamespace(get_feature_flag=get_flag),
        "requires_signup": requires_signup,
        "effective_signup_capacity": capacity,
        "confirmed_signup_count": confirmed,
    }
    if annotated is not ...:
        attrs["_annotated_signup_status"] = annotated
    return SimpleNamespace(**attrs), get_flag

def test_V2_098_BB_01_annotated_status_full():
    sub, get_flag = _make_sub(annotated=SignupStatus.FULL)
    assert Submission.signup_status.func(sub) == SignupStatus.FULL
    get_flag.assert_not_called()

def test_V2_098_BB_02_annotated_status_none():
    sub, get_flag = _make_sub(annotated=None)
    assert Submission.signup_status.func(sub) is None
    get_flag.assert_not_called()

def test_V2_098_BB_03_feature_flag_disabled_returns_none():
    sub, get_flag = _make_sub(flag=False)
    assert Submission.signup_status.func(sub) is None
    get_flag.assert_called_once_with("attendee_signup")

def test_V2_098_BB_04_requires_signup_false_returns_none():
    sub, _ = _make_sub(flag=True, requires_signup=False)
    assert Submission.signup_status.func(sub) is None

def test_V2_098_BB_05_unlimited_capacity_returns_open():
    sub, _ = _make_sub(flag=True, requires_signup=True, capacity=None, confirmed=50)
    assert Submission.signup_status.func(sub) == SignupStatus.OPEN

def test_V2_098_BB_06_below_capacity_returns_open():
    sub, _ = _make_sub(flag=True, requires_signup=True, capacity=20, confirmed=5)
    assert Submission.signup_status.func(sub) == SignupStatus.OPEN

def test_V2_098_BB_07_above_capacity_returns_full():
    sub, _ = _make_sub(flag=True, requires_signup=True, capacity=20, confirmed=25)
    assert Submission.signup_status.func(sub) == SignupStatus.FULL

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_sub_bva(capacity, confirmed):
    return SimpleNamespace(
        event=SimpleNamespace(get_feature_flag=lambda name: True),
        requires_signup=True,
        effective_signup_capacity=capacity,
        confirmed_signup_count=confirmed,
    )

def test_V2_098_BB_08_confirmed_capacity_minus_1():
    assert Submission.signup_status.func(_make_sub_bva(10, 9)) == SignupStatus.OPEN

def test_V2_098_BB_09_confirmed_equals_capacity():
    assert Submission.signup_status.func(_make_sub_bva(10, 10)) == SignupStatus.FULL

def test_V2_098_BB_10_confirmed_capacity_plus_1():
    assert Submission.signup_status.func(_make_sub_bva(10, 11)) == SignupStatus.FULL

def test_V2_098_BB_11_zero_capacity_zero_confirmed():
    assert Submission.signup_status.func(_make_sub_bva(0, 0)) == SignupStatus.FULL

def test_V2_098_BB_12_zero_capacity_one_confirmed():
    assert Submission.signup_status.func(_make_sub_bva(0, 1)) == SignupStatus.FULL

def test_V2_098_BB_13_one_capacity_zero_confirmed():
    assert Submission.signup_status.func(_make_sub_bva(1, 0)) == SignupStatus.OPEN
```
