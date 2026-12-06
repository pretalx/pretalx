# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-283` (`OrderActionMixin.order_handler`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/views/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_283_OrderActionMixin_order_handler.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.POST["order"] | P1: chuỗi không rỗng chứa danh sách ID phân cách bởi , → gọi reorder_queryset rồi gọi self.list; P2: chuỗi rỗng "" hoặc thiếu khóa "order" → bỏ qua reorder_queryset, chỉ gọi self.list | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-283-BB-01` | Phân hoạch | request.POST["order"]: P1 | self.get_queryset() trả về qs, self.list trả về resp, stub reorder_queryset | request.POST = {'order': '3,1,2'}, args=('a',), kwargs={'k': 1} | Gọi reorder_queryset(qs, ['3', '1', '2']) và trả về resp từ self.list(request, 'a', k=1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-283-BB-02` | Phân hoạch | request.POST["order"]: P2 (thiếu khóa) | self.get_queryset() trả về qs, self.list trả về resp, stub reorder_queryset | request.POST = {} | Không gọi reorder_queryset, trả về resp từ self.list(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-283-BB-03` | Phân hoạch | request.POST["order"]: P2 (chuỗi rỗng) | self.get_queryset() trả về qs, self.list trả về resp, stub reorder_queryset | request.POST = {'order': ''} | Không gọi reorder_queryset, trả về resp từ self.list(request) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_283_OrderActionMixin_order_handler.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_283_OrderActionMixin_order_handler.py
"""V2-283 (OrderActionMixin.order_handler) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.POST["order"]
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pretalx.common.views.mixins as mixins_mod

from pretalx.common.views.mixins import OrderActionMixin

def test_V2_283_BB_01_reorders_when_order_provided(monkeypatch):
    reorder = MagicMock()
    monkeypatch.setattr(mixins_mod, "reorder_queryset", reorder)

    qs = object()
    response = object()
    list_mock = MagicMock(return_value=response)
    view = SimpleNamespace(get_queryset=lambda: qs, list=list_mock)
    req = SimpleNamespace(POST={"order": "3,1,2"})

    result = OrderActionMixin.order_handler(view, req, "a", k=1)

    reorder.assert_called_once_with(qs, ["3", "1", "2"])
    list_mock.assert_called_once_with(req, "a", k=1)
    assert result is response

def test_V2_283_BB_02_skips_reorder_when_order_missing(monkeypatch):
    reorder = MagicMock()
    monkeypatch.setattr(mixins_mod, "reorder_queryset", reorder)

    response = object()
    list_mock = MagicMock(return_value=response)
    view = SimpleNamespace(get_queryset=MagicMock(), list=list_mock)
    req = SimpleNamespace(POST={})

    result = OrderActionMixin.order_handler(view, req)

    reorder.assert_not_called()
    list_mock.assert_called_once_with(req)
    assert result is response

def test_V2_283_BB_03_skips_reorder_when_order_empty(monkeypatch):
    reorder = MagicMock()
    monkeypatch.setattr(mixins_mod, "reorder_queryset", reorder)

    response = object()
    list_mock = MagicMock(return_value=response)
    view = SimpleNamespace(get_queryset=MagicMock(), list=list_mock)
    req = SimpleNamespace(POST={"order": ""})

    result = OrderActionMixin.order_handler(view, req)

    reorder.assert_not_called()
    list_mock.assert_called_once_with(req)
    assert result is response
```
