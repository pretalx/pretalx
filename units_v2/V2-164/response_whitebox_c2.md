# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-164` (`CRUDView.dispatch`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/generic.py` (dòng 353–358)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_164_CRUDView_dispatch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-164-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT` | L354→L355 (Đúng); L356→L357 (Đúng) |
| P2 | V2-164-WB-02 | `START → 1 → 3 → 5 → EXIT` | L354→L356 (Sai); L356→L358 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-164-WB-01 | P1 | `test_c2_l354_true_and_l356_true` | super_dispatch = MagicMock(); target = object(); view = _make_view(is_generic=False, has_perm=False, obj=target) (+1 thiết lập) | assert view.dispatch(req, 'a', b=2) == 'FORBIDDEN'; assert view.object is target; view.get_object.assert_called_once_with() (+3 assert) | L354→L355 (Đúng); L356→L357 (Đúng) | Pass |
| V2-164-WB-02 | P2 | `test_c2_l354_false_and_l356_false` | super_dispatch = MagicMock(return_value='DISPATCHED'); view = _make_view(is_generic=True, has_perm=True); req = SimpleNamespace() | assert view.dispatch(req, 'a', b=2) == 'DISPATCHED'; view.get_object.assert_not_called(); view.has_permission.assert_called_once_with('perm.code') (+2 assert) | L354→L356 (Sai); L356→L358 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_164_CRUDView_dispatch.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_164_CRUDView_dispatch.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.common.views.generic import CRUDView
from pretalx.common.views.mixins import ConfirmDialogMixin


def _make_view(is_generic, has_perm, obj=None):
    view = CRUDView()
    view.__dict__["is_generic"] = is_generic
    view.get_object = MagicMock(return_value=obj)
    view.get_permission_required = MagicMock(return_value="perm.code")
    view.has_permission = MagicMock(return_value=has_perm)
    view.permission_denied = MagicMock(return_value="FORBIDDEN")
    return view


def test_c2_l354_true_and_l356_true(monkeypatch):
    """Nhánh L354->L355 (Đúng) và L356->L357 (Đúng): tải object rồi từ chối quyền."""
    super_dispatch = MagicMock()
    monkeypatch.setattr(ConfirmDialogMixin, "dispatch", super_dispatch)

    target = object()
    view = _make_view(is_generic=False, has_perm=False, obj=target)
    req = SimpleNamespace()

    assert view.dispatch(req, "a", b=2) == "FORBIDDEN"
    assert view.object is target
    view.get_object.assert_called_once_with()
    view.has_permission.assert_called_once_with("perm.code")
    view.permission_denied.assert_called_once_with()
    super_dispatch.assert_not_called()


def test_c2_l354_false_and_l356_false(monkeypatch):
    """Nhánh L354->L356 (Sai) và L356->L358 (Sai): bỏ qua get_object và gọi super().dispatch."""
    super_dispatch = MagicMock(return_value="DISPATCHED")
    monkeypatch.setattr(ConfirmDialogMixin, "dispatch", super_dispatch)

    view = _make_view(is_generic=True, has_perm=True)
    req = SimpleNamespace()

    assert view.dispatch(req, "a", b=2) == "DISPATCHED"
    view.get_object.assert_not_called()
    view.has_permission.assert_called_once_with("perm.code")
    view.permission_denied.assert_not_called()
    super_dispatch.assert_called_once_with(req, "a", b=2)
```
