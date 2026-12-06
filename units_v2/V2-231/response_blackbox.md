# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-231` (`SubmissionsEditView.signup_capacity`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/cfp/views/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_231_SubmissionsEditView_signup_capacity.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.signup_enabled | P1: False → trả về None; P2: True → trả về self.object.effective_signup_capacity | không có |
| Self.object.effective_signup_capacity | P1: số nguyên dương (vd. 50); P2: None (không giới hạn chỗ) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-231-BB-01` | Phân hoạch | self.signup_enabled: P1 | view.signup_enabled = False; view.object.effective_signup_capacity = 50 | view.signup_capacity | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-231-BB-02` | Phân hoạch | self.signup_enabled: P2; effective_signup_capacity: P1 | view.signup_enabled = True; view.object.effective_signup_capacity = 50 | view.signup_capacity | Trả về 50 | Đúng như kết quả mong đợi | **Pass** |
| `V2-231-BB-03` | Phân hoạch | self.signup_enabled: P2; effective_signup_capacity: P2 | view.signup_enabled = True; view.object.effective_signup_capacity = None | view.signup_capacity | Trả về None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_231_SubmissionsEditView_signup_capacity.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_231_SubmissionsEditView_signup_capacity.py
"""V2-231 (SubmissionsEditView.signup_capacity) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.signup_enabled, self.object.effective_signup_capacity
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.cfp.views.user import SubmissionsEditView

pytestmark = pytest.mark.unit

def _make_view(signup_enabled, effective_signup_capacity):
    view = SubmissionsEditView()
    view.__dict__["signup_enabled"] = signup_enabled
    view.object = SimpleNamespace(effective_signup_capacity=effective_signup_capacity)
    return view

def test_V2_231_BB_01_signup_disabled_returns_none():
    view = _make_view(signup_enabled=False, effective_signup_capacity=50)
    assert view.signup_capacity is None

def test_V2_231_BB_02_signup_enabled_returns_integer_capacity():
    view = _make_view(signup_enabled=True, effective_signup_capacity=50)
    assert view.signup_capacity == 50

def test_V2_231_BB_03_signup_enabled_returns_none_when_unlimited():
    view = _make_view(signup_enabled=True, effective_signup_capacity=None)
    assert view.signup_capacity is None
```
