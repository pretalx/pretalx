# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-217` (`ActivityLogMixin.log`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/views/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_217_ActivityLogMixin_log.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.user | P1: đã đăng nhập (is_anonymous=False) và có quyền self.log_permission trên self.event (has_perm == True) | P2: ẩn danh (is_anonymous=True) → PermissionDenied; P3: đã đăng nhập nhưng không có quyền (has_perm == False) → PermissionDenied |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-217-BB-01` | Phân hoạch | request.user: P1 | user.is_anonymous=False, has_perm trả về True; stub get_object, paginate_queryset, ActivityLogSerializer, get_paginated_response | ActivityLogMixin.log(view_stub, request) | Gọi đúng chuỗi truy vấn logged_actions().select_related("person", "event"), phân trang, serialize và trả về response phân trang | Đúng như kết quả mong đợi | **Pass** |
| `V2-217-BB-02` | Phân hoạch | request.user: P2 | user.is_anonymous=True | ActivityLogMixin.log(view_stub, request) | Ném exceptions.PermissionDenied, không gọi get_object | Đúng như kết quả mong đợi | **Pass** |
| `V2-217-BB-03` | Phân hoạch | request.user: P3 | user.is_anonymous=False, has_perm trả về False | ActivityLogMixin.log(view_stub, request) | Ném exceptions.PermissionDenied, không gọi get_object | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_217_ActivityLogMixin_log.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_217_ActivityLogMixin_log.py
"""V2-217 (ActivityLogMixin.log) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from rest_framework import exceptions

from pretalx.api.views import mixins as mixins_module

from pretalx.api.views.mixins import ActivityLogMixin

pytestmark = pytest.mark.unit

def _make_view_stub():
    logs_qs = MagicMock()
    selected_logs = MagicMock()
    logs_qs.select_related.return_value = selected_logs
    obj = MagicMock()
    obj.logged_actions.return_value = logs_qs

    page = ["log1"]
    response = SimpleNamespace(data={"results": [{"id": 1}]})
    ctx = {"api_version": "v1"}

    view = SimpleNamespace(
        event=SimpleNamespace(slug="conf"),
        log_permission="event.view_logs",
        get_object=MagicMock(return_value=obj),
        paginate_queryset=MagicMock(return_value=page),
        get_serializer_context=MagicMock(return_value=ctx),
        get_paginated_response=MagicMock(return_value=response),
    )
    return view, obj, logs_qs, selected_logs, page, ctx, response

def test_V2_217_BB_01(monkeypatch):
    view, obj, logs_qs, selected_logs, page, ctx, response = _make_view_stub()
    serializer_instance = SimpleNamespace(data=[{"id": 1}])
    serializer_cls = MagicMock(return_value=serializer_instance)
    monkeypatch.setattr(mixins_module, "ActivityLogSerializer", serializer_cls)

    user = SimpleNamespace(is_anonymous=False, has_perm=MagicMock(return_value=True))
    request = SimpleNamespace(user=user)

    result = ActivityLogMixin.log(view, request)

    assert result is response
    user.has_perm.assert_called_once_with("event.view_logs", view.event)
    view.get_object.assert_called_once()
    obj.logged_actions.assert_called_once()
    logs_qs.select_related.assert_called_once_with("person", "event")
    view.paginate_queryset.assert_called_once_with(selected_logs)
    serializer_cls.assert_called_once_with(page, many=True, context=ctx)
    view.get_paginated_response.assert_called_once_with([{"id": 1}])

def test_V2_217_BB_02():
    view, *_ = _make_view_stub()
    user = SimpleNamespace(is_anonymous=True, has_perm=MagicMock(return_value=True))
    request = SimpleNamespace(user=user)

    with pytest.raises(exceptions.PermissionDenied):
        ActivityLogMixin.log(view, request)

    view.get_object.assert_not_called()
    user.has_perm.assert_not_called()

def test_V2_217_BB_03():
    view, *_ = _make_view_stub()
    user = SimpleNamespace(is_anonymous=False, has_perm=MagicMock(return_value=False))
    request = SimpleNamespace(user=user)

    with pytest.raises(exceptions.PermissionDenied):
        ActivityLogMixin.log(view, request)

    user.has_perm.assert_called_once_with("event.view_logs", view.event)
    view.get_object.assert_not_called()
```
