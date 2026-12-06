# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-282` (`has_event_access_perm`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/views/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_282_has_event_access_perm.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.user (quyền has_perm) | P1: có quyền (has_perm trả về True) → trả về True; P2: không có quyền (has_perm trả về False) → kiểm tra get_event_access_user(request) | không có |
| Request (trạng thái get_event_access_user(request), khi request.user không có quyền) | P1: trả về user có quyền → True; P2: trả về user không có quyền → False; P3: trả về None → False | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-282-BB-01` | Phân hoạch | request.user: P1 | request.user.has_perm trả về True | has_event_access_perm(request, 'event.view', obj) | Trả về True, không gọi get_event_access_user | Đúng như kết quả mong đợi | **Pass** |
| `V2-282-BB-02` | Phân hoạch | request.user: P2; get_event_access_user: P1 | request.user.has_perm trả về False; get_event_access_user trả về user có has_perm=True | has_event_access_perm(request, 'event.view', obj) | Trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-282-BB-03` | Phân hoạch | request.user: P2; get_event_access_user: P2 | request.user.has_perm trả về False; get_event_access_user trả về user có has_perm=False | has_event_access_perm(request, 'event.view', obj) | Trả về False | Đúng như kết quả mong đợi | **Pass** |
| `V2-282-BB-04` | Phân hoạch | request.user: P2; get_event_access_user: P3 | request.user.has_perm trả về False; get_event_access_user trả về None | has_event_access_perm(request, 'event.view', obj) | Trả về False | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_282_has_event_access_perm.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_282_has_event_access_perm.py
"""V2-282 (has_event_access_perm) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user (quyền has_perm), request (trạng thái get_event_access_user(request), khi request.user không có quyền)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pretalx.common.views.mixins as mixins_mod

from pretalx.common.views.mixins import has_event_access_perm

def test_V2_282_BB_01_request_user_has_perm_returns_true(monkeypatch):
    fallback = MagicMock()
    monkeypatch.setattr(mixins_mod, "get_event_access_user", fallback)
    user = SimpleNamespace(has_perm=lambda perm, obj: True)
    req = SimpleNamespace(user=user)

    assert has_event_access_perm(req, "event.view", object()) is True
    fallback.assert_not_called()

def test_V2_282_BB_02_fallback_user_has_perm_returns_true(monkeypatch):
    fallback_user = SimpleNamespace(has_perm=lambda perm, obj: True)
    monkeypatch.setattr(
        mixins_mod, "get_event_access_user", lambda request: fallback_user
    )
    req = SimpleNamespace(user=SimpleNamespace(has_perm=lambda perm, obj: False))

    assert has_event_access_perm(req, "event.view", object()) is True

def test_V2_282_BB_03_fallback_user_lacks_perm_returns_false(monkeypatch):
    fallback_user = SimpleNamespace(has_perm=lambda perm, obj: False)
    monkeypatch.setattr(
        mixins_mod, "get_event_access_user", lambda request: fallback_user
    )
    req = SimpleNamespace(user=SimpleNamespace(has_perm=lambda perm, obj: False))

    assert has_event_access_perm(req, "event.view", object()) is False

def test_V2_282_BB_04_no_fallback_user_returns_false(monkeypatch):
    monkeypatch.setattr(mixins_mod, "get_event_access_user", lambda request: None)
    req = SimpleNamespace(user=SimpleNamespace(has_perm=lambda perm, obj: False))

    assert has_event_access_perm(req, "event.view", object()) is False
```
