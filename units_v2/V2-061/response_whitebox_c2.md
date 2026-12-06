# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-061` (`PermissionRequired.permission_action`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/mixins.py` (dòng 175–189)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_061_PermissionRequired_permission_action.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 17`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **6 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-061-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT ; START → 1 → 9 → 10 → EXIT` | L177→L178 (Đúng); L178→L180 (Đúng); L180→L181 (Đúng) |
| P2 | V2-061-WB-02 | `START → 1 → 2 → 3 → 5 → EXIT ; START → 1 → 9 → 10 → EXIT` | L177→L178 (Đúng); L178→L180 (Đúng); L180→L182 (Sai) |
| P3 | V2-061-WB-03 | `START → 1 → 2 → 6 → 7 → EXIT ; START → 1 → 9 → 10 → EXIT` | L177→L178 (Đúng); L178→L183 (Sai); L183→L185 (Đúng) |
| P4 | V2-061-WB-04 | `START → 1 → 2 → 6 → 8 → EXIT ; START → 1 → 9 → 10 → EXIT` | L177→L178 (Đúng); L178→L183 (Sai); L183→L186 (Sai) |
| P5 | V2-061-WB-05 | `START → 1 → 9 → 10 → EXIT` | L177→L187 (Sai); L187→L188 (Đúng) |
| P6 | V2-061-WB-06 | `START → 1 → 9 → 11 → EXIT` | L177→L187 (Sai); L187→L189 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-061-WB-01 | P1 | `test_c2_kwargs_no_id_create_perm_denied_raises_404` | view = _make_view(kwargs={'event': 'demo'}, create_perm='perm.create', allowed=()); _ = view.permission_action | Ném ngoại lệ (pytest.raises(Http404)) | L177→L178 (Đúng); L178→L180 (Đúng); L180→L181 (Đúng) | Pass |
| V2-061-WB-02 | P2 | `test_c2_kwargs_no_id_create_perm_allowed_returns_create` | view = _make_view(kwargs={'event': 'demo'}, create_perm='perm.create', allowed=('perm.cre… | assert view.permission_action == 'create' | L177→L178 (Đúng); L178→L180 (Đúng); L180→L182 (Sai) | Pass |
| V2-061-WB-03 | P3 | `test_c2_kwargs_no_id_no_create_perm_write_allowed` | view = _make_view(kwargs={'event': 'demo'}, create_perm=None, allowed=('event.update',)) | assert view.permission_action == 'create' | L177→L178 (Đúng); L178→L183 (Sai); L183→L185 (Đúng) | Pass |
| V2-061-WB-04 | P4 | `test_c2_kwargs_no_id_no_create_perm_write_denied` | view = _make_view(kwargs={'event': 'demo'}, create_perm=None, allowed=()) | assert view.permission_action == 'view' | L177→L178 (Đúng); L178→L183 (Sai); L183→L186 (Sai) | Pass |
| V2-061-WB-05 | P5 | `test_c2_kwargs_with_pk_write_allowed` | view = _make_view(kwargs={'pk': 10}, allowed=('event.update',)) | assert view.permission_action == 'edit' | L177→L187 (Sai); L187→L188 (Đúng) | Pass |
| V2-061-WB-06 | P6 | `test_c2_kwargs_empty_write_denied` | view = _make_view(kwargs={}, allowed=()) | assert view.permission_action == 'view' | L177→L187 (Sai); L187→L189 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_061_PermissionRequired_permission_action.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_061_PermissionRequired_permission_action.py
# V2-061 (PermissionRequired.permission_action) — Bộ test Hộp trắng (C2)
import pytest
from django.http import Http404

from pretalx.common.views.mixins import PermissionRequired

pytestmark = pytest.mark.unit


def _make_view(*, kwargs, create_perm=None, write_perm="event.update", allowed=()):
    view = object.__new__(PermissionRequired)
    if kwargs is not None:
        view.kwargs = kwargs
    view.create_permission_required = create_perm
    view.write_permission_required = write_perm
    view._check_permission = lambda perm: perm in allowed
    return view


def test_c2_kwargs_no_id_create_perm_denied_raises_404():
    # L177->L178 (T), L178->L180 (T), L180->L181 (T)
    view = _make_view(kwargs={"event": "demo"}, create_perm="perm.create", allowed=())
    with pytest.raises(Http404):
        _ = view.permission_action


def test_c2_kwargs_no_id_create_perm_allowed_returns_create():
    # L177->L178 (T), L178->L180 (T), L180->L182 (F)
    view = _make_view(
        kwargs={"event": "demo"}, create_perm="perm.create", allowed=("perm.create",)
    )
    assert view.permission_action == "create"


def test_c2_kwargs_no_id_no_create_perm_write_allowed():
    # L177->L178 (T), L178->L183 (F), L183->L185 (T)
    view = _make_view(
        kwargs={"event": "demo"}, create_perm=None, allowed=("event.update",)
    )
    assert view.permission_action == "create"


def test_c2_kwargs_no_id_no_create_perm_write_denied():
    # L177->L178 (T), L178->L183 (F), L183->L186 (F)
    view = _make_view(kwargs={"event": "demo"}, create_perm=None, allowed=())
    assert view.permission_action == "view"


def test_c2_kwargs_with_pk_write_allowed():
    # L177->L187 (F), L187->L188 (T)
    view = _make_view(kwargs={"pk": 10}, allowed=("event.update",))
    assert view.permission_action == "edit"


def test_c2_kwargs_empty_write_denied():
    # L177->L187 (F), L187->L189 (F)
    view = _make_view(kwargs={}, allowed=())
    assert view.permission_action == "view"
```
