# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-335` (`EventWizard.dispatch`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_335_EventWizard_dispatch.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.has_permission() | P1: True (có quyền); P2: False (không có quyền) | không có |
| Self.organisers.exists() | P1: True (có ít nhất 1 organiser); P2: False (không có organiser nào) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-335-BB-01` | Phân hoạch | has_permission: P1 (True); organisers.exists: P2 (False) | has_permission() trả True, organisers.exists() trả False | view.dispatch(request) | Ném PermissionDenied, không gọi super().dispatch | Đúng như kết quả mong đợi | **Pass** |
| `V2-335-BB-02` | Phân hoạch | has_permission: P1 (True); organisers.exists: P1 (True) | has_permission() trả True, organisers.exists() trả True, stub super().dispatch | view.dispatch(request) | Không ném lỗi, trả về kết quả super().dispatch(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-335-BB-03` | Phân hoạch | has_permission: P2 (False); organisers.exists: P2 (False) | has_permission() trả False, organisers.exists() trả False, stub super().dispatch | view.dispatch(request) | Không ném PermissionDenied (ngắn mạch and), trả về kết quả super().dispatch(request) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_335_EventWizard_dispatch.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_335_EventWizard_dispatch.py
"""V2-335 (EventWizard.dispatch) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.has_permission(), self.organisers.exists()
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.core.exceptions import PermissionDenied

from pretalx.orga.views.event import EventWizard

pytestmark = pytest.mark.unit

def _make_view(has_perm, has_organisers):
    view = EventWizard()
    view.has_permission = lambda: has_perm
    view.organisers = SimpleNamespace(exists=lambda: has_organisers)
    return view

def test_v2_335_bb_01_has_permission_and_no_organisers(monkeypatch):
    """V2-335-BB-01: has_permission()=True và organisers.exists()=False -> PermissionDenied."""
    view = _make_view(has_perm=True, has_organisers=False)
    super_mock = MagicMock()
    monkeypatch.setattr(EventWizard.__mro__[1], "dispatch", super_mock, raising=False)

    with pytest.raises(PermissionDenied):
        view.dispatch(SimpleNamespace())
    super_mock.assert_not_called()

def test_v2_335_bb_02_has_permission_and_has_organisers(monkeypatch):
    """V2-335-BB-02: has_permission()=True và organisers.exists()=True -> gọi super().dispatch."""
    view = _make_view(has_perm=True, has_organisers=True)
    req = SimpleNamespace()
    super_mock = MagicMock(return_value="SUPER_DISPATCH")
    monkeypatch.setattr(EventWizard.__mro__[1], "dispatch", super_mock, raising=False)

    assert view.dispatch(req) == "SUPER_DISPATCH"
    super_mock.assert_called_once_with(req)

def test_v2_335_bb_03_no_permission_short_circuits(monkeypatch):
    """V2-335-BB-03: has_permission()=False -> ngắn mạch and, gọi super().dispatch."""
    view = _make_view(has_perm=False, has_organisers=False)
    req = SimpleNamespace()
    super_mock = MagicMock(return_value="SUPER_DISPATCH")
    monkeypatch.setattr(EventWizard.__mro__[1], "dispatch", super_mock, raising=False)

    assert view.dispatch(req) == "SUPER_DISPATCH"
    super_mock.assert_called_once_with(req)
```
