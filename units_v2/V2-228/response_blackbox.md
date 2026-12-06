# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-228` (`EventStartpage.can_submit`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/cfp/views/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_228_EventStartpage_can_submit.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.event.cfp.is_open_without_access_code | P1: True → trả về True; P2: False → kiểm tra self.access_code | — |
| Self.access_code | P1: đối tượng có is_valid=True; P2: đối tượng có is_valid=False; P3: None | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-228-BB-01` | Phân hoạch | is_open_without_access_code: P1 (True); access_code: P3 (None) | cfp.is_open_without_access_code = True, access_code = None | view.can_submit() | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-228-BB-02` | Phân hoạch | is_open_without_access_code: P2 (False); access_code: P1 (is_valid=True) | cfp.is_open_without_access_code = False, access_code.is_valid = True | view.can_submit() | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-228-BB-03` | Phân hoạch | is_open_without_access_code: P2 (False); access_code: P2 (is_valid=False) | cfp.is_open_without_access_code = False, access_code.is_valid = False | view.can_submit() | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-228-BB-04` | Phân hoạch | is_open_without_access_code: P2 (False); access_code: P3 (None) | cfp.is_open_without_access_code = False, access_code = None | view.can_submit() | False | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_228_EventStartpage_can_submit.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_228_EventStartpage_can_submit.py
"""V2-228 (EventStartpage.can_submit) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.event.cfp.is_open_without_access_code, self.access_code
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.cfp.views.event import EventStartpage

pytestmark = pytest.mark.unit

def _make_view(is_open, access_code):
    view = object.__new__(EventStartpage)
    view.request = SimpleNamespace(
        event=SimpleNamespace(
            cfp=SimpleNamespace(is_open_without_access_code=is_open)
        )
    )
    view.access_code = access_code
    return view

def test_v2_228_bb_01_open_without_access_code_returns_true():
    view = _make_view(is_open=True, access_code=None)
    assert view.can_submit() is True

def test_v2_228_bb_02_closed_with_valid_access_code_returns_true():
    view = _make_view(is_open=False, access_code=SimpleNamespace(is_valid=True))
    assert view.can_submit() is True

def test_v2_228_bb_03_closed_with_invalid_access_code_returns_false():
    view = _make_view(is_open=False, access_code=SimpleNamespace(is_valid=False))
    assert view.can_submit() is False

def test_v2_228_bb_04_closed_without_access_code_returns_false():
    view = _make_view(is_open=False, access_code=None)
    assert view.can_submit() is False
```
