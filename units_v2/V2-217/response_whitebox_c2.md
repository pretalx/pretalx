# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-217` (`ActivityLogMixin.log`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/views/mixins.py` (dòng 130–142)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_217_ActivityLogMixin_log.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-217-WB-01 | `START → 1 → 3 → EXIT` | L132→L136 (Sai) |
| P2 | V2-217-WB-02 | `START → 1 → 2 → EXIT` | L132→L135 (Đúng) |
| P3 | V2-217-WB-03 | `START → 1 → 2 → EXIT` | L132→L135 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-217-WB-01 | P1 | `test_V2_217_C2_branch_L132_false_returns_paginated_logs` | selected = ['entry']; logs_qs = MagicMock(); logs_qs.select_related.return_value = selected (+7 thiết lập) | assert result is paginated_resp; serializer_cls.assert_called_once_with(selected, many=True, context={'ctx': 1}); view.get_paginated_response.assert_called_once_with([{'action': 'edit'}]) | L132→L136 (Sai) | Pass |
| V2-217-WB-02 | P2 | `test_V2_217_C2_branch_L132_true_anonymous_raises` | view = SimpleNamespace(event=SimpleNamespace(slug='conf'), log_permission='event.view_log…; request = SimpleNamespace(user=SimpleNamespace(is_anonymous=True, has_perm=MagicMock())); ActivityLogMixin.log(view, request) | Ném ngoại lệ (pytest.raises(exceptions.PermissionDenied)); view.get_object.assert_not_called() | L132→L135 (Đúng) | Pass |
| V2-217-WB-03 | P3 | `test_V2_217_C2_branch_L132_true_no_perm_raises` | view = SimpleNamespace(event=SimpleNamespace(slug='conf'), log_permission='event.view_log…; request = SimpleNamespace(user=SimpleNamespace(is_anonymous=False, has_perm=MagicMock(ret…; ActivityLogMixin.log(view, request) | Ném ngoại lệ (pytest.raises(exceptions.PermissionDenied)); request.user.has_perm.assert_called_once_with('event.view_logs', view.event); view.get_object.assert_not_called() | L132→L135 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_217_ActivityLogMixin_log.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_217_ActivityLogMixin_log.py
# V2-217 (ActivityLogMixin.log) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from rest_framework import exceptions

from pretalx.api.views import mixins as mixins_module
from pretalx.api.views.mixins import ActivityLogMixin

pytestmark = pytest.mark.unit


def test_V2_217_C2_branch_L132_true_anonymous_raises():
    view = SimpleNamespace(
        event=SimpleNamespace(slug="conf"),
        log_permission="event.view_logs",
        get_object=MagicMock(),
    )
    request = SimpleNamespace(
        user=SimpleNamespace(is_anonymous=True, has_perm=MagicMock())
    )

    with pytest.raises(exceptions.PermissionDenied):
        ActivityLogMixin.log(view, request)

    view.get_object.assert_not_called()


def test_V2_217_C2_branch_L132_true_no_perm_raises():
    view = SimpleNamespace(
        event=SimpleNamespace(slug="conf"),
        log_permission="event.view_logs",
        get_object=MagicMock(),
    )
    request = SimpleNamespace(
        user=SimpleNamespace(is_anonymous=False, has_perm=MagicMock(return_value=False))
    )

    with pytest.raises(exceptions.PermissionDenied):
        ActivityLogMixin.log(view, request)

    request.user.has_perm.assert_called_once_with("event.view_logs", view.event)
    view.get_object.assert_not_called()


def test_V2_217_C2_branch_L132_false_returns_paginated_logs(monkeypatch):
    selected = ["entry"]
    logs_qs = MagicMock()
    logs_qs.select_related.return_value = selected
    obj = MagicMock()
    obj.logged_actions.return_value = logs_qs
    paginated_resp = object()

    view = SimpleNamespace(
        event=SimpleNamespace(slug="conf"),
        log_permission="event.view_logs",
        get_object=MagicMock(return_value=obj),
        paginate_queryset=MagicMock(return_value=selected),
        get_serializer_context=MagicMock(return_value={"ctx": 1}),
        get_paginated_response=MagicMock(return_value=paginated_resp),
    )
    serializer_cls = MagicMock(return_value=SimpleNamespace(data=[{"action": "edit"}]))
    monkeypatch.setattr(mixins_module, "ActivityLogSerializer", serializer_cls)

    request = SimpleNamespace(
        user=SimpleNamespace(is_anonymous=False, has_perm=MagicMock(return_value=True))
    )

    result = ActivityLogMixin.log(view, request)

    assert result is paginated_resp
    serializer_cls.assert_called_once_with(selected, many=True, context={"ctx": 1})
    view.get_paginated_response.assert_called_once_with([{"action": "edit"}])
```
