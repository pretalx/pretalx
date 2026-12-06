# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-215` (`SubmitterAccessCodeViewSet.perform_destroy`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/views/access_code.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_215_SubmitterAccessCodeViewSet_perform_destroy.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Instance | P1: mã truy cập chưa sử dụng (can_delete_access_code(instance) == True) | P2: mã truy cập đã sử dụng (can_delete_access_code(instance) == False) → ValidationError |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-215-BB-01` | Phân hoạch | instance: P1 | Stub can_delete_access_code trả về True, stub super().perform_destroy | view.perform_destroy(code_obj) | Gọi super().perform_destroy(code_obj), trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-215-BB-02` | Phân hoạch | instance: P2 | Stub can_delete_access_code trả về False, stub super().perform_destroy | view.perform_destroy(code_obj) | Ném ValidationError("You cannot delete an access code that has been used already.") và không gọi super().perform_destroy | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_215_SubmitterAccessCodeViewSet_perform_destroy.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_215_SubmitterAccessCodeViewSet_perform_destroy.py
"""V2-215 (SubmitterAccessCodeViewSet.perform_destroy) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): instance
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from rest_framework import exceptions

from pretalx.api.views import access_code as access_code_module

from pretalx.api.views.access_code import SubmitterAccessCodeViewSet

from pretalx.api.views.mixins import PretalxViewSetMixin

pytestmark = pytest.mark.unit

def test_V2_215_BB_01(monkeypatch):
    super_destroy = MagicMock()
    monkeypatch.setattr(access_code_module, "can_delete_access_code", lambda inst: True)
    monkeypatch.setattr(PretalxViewSetMixin, "perform_destroy", super_destroy)

    view = SubmitterAccessCodeViewSet.__new__(SubmitterAccessCodeViewSet)
    code_obj = SimpleNamespace(code="FREE2026")

    result = view.perform_destroy(code_obj)

    assert result is None
    super_destroy.assert_called_once_with(code_obj)

def test_V2_215_BB_02(monkeypatch):
    super_destroy = MagicMock()
    monkeypatch.setattr(
        access_code_module, "can_delete_access_code", lambda inst: False
    )
    monkeypatch.setattr(PretalxViewSetMixin, "perform_destroy", super_destroy)

    view = SubmitterAccessCodeViewSet.__new__(SubmitterAccessCodeViewSet)
    code_obj = SimpleNamespace(code="USED2026")

    with pytest.raises(
        exceptions.ValidationError,
        match="You cannot delete an access code that has been used already.",
    ):
        view.perform_destroy(code_obj)

    super_destroy.assert_not_called()
```
