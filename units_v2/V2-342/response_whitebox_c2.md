# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-342` (`TeamView.invite_form`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 102–108)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_342_TeamView_invite_form.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-342-WB-01 | `START → 1 → 2 → EXIT` | L103→L104 (Đúng) |
| P2 | V2-342-WB-02 | `START → 1 → 3 → EXIT` | L103→L105 (Sai) |
| P3 | V2-342-WB-03 | `START → 1 → 2 → EXIT` | L103→L104 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-342-WB-01 | P1 | `test_c2_branch_L103_to_L104_true_no_object` | form_cls = MagicMock(); view = TeamView(); view.action = 'update' (+2 thiết lập) | assert view.invite_form is None; form_cls.assert_not_called() | L103→L104 (Đúng) | Pass |
| V2-342-WB-02 | P2 | `test_c2_branch_L103_to_L105_false_bound_and_unbound` | bound_sentinel = object(); unbound_sentinel = object(); form_cls = MagicMock(side_effect=[bound_sentinel, unbound_sentinel]) (+9 thiết lập) | assert view_bound.invite_form is bound_sentinel; assert view_unbound.invite_form is unbound_sentinel; assert form_cls.call_args_list[0].args == (post_data,) (+3 assert) | L103→L105 (Sai) | Pass |
| V2-342-WB-03 | P3 | `test_c2_branch_L103_to_L104_true_invalid_action` | form_cls = MagicMock(); view = TeamView(); view.action = 'list' (+2 thiết lập) | assert view.invite_form is None; form_cls.assert_not_called() | L103→L104 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_342_TeamView_invite_form.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_342_TeamView_invite_form.py
# V2-342 (TeamView.invite_form) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import organiser as organiser_views
from pretalx.orga.views.organiser import TeamView

pytestmark = pytest.mark.unit


def test_c2_branch_L103_to_L104_true_invalid_action(monkeypatch):
    """Phủ nhánh L103->L104 (Đúng) do self.action không thuộc ('update', 'detail')."""
    form_cls = MagicMock()
    monkeypatch.setattr(organiser_views, "TeamInviteForm", form_cls)

    view = TeamView()
    view.action = "list"
    view.object = SimpleNamespace(pk=1)
    view.request = SimpleNamespace(method="GET", POST={})

    assert view.invite_form is None
    form_cls.assert_not_called()


def test_c2_branch_L103_to_L104_true_no_object(monkeypatch):
    """Phủ nhánh L103->L104 (Đúng) do self.object là None."""
    form_cls = MagicMock()
    monkeypatch.setattr(organiser_views, "TeamInviteForm", form_cls)

    view = TeamView()
    view.action = "update"
    view.object = None
    view.request = SimpleNamespace(method="POST", POST={"form": "invite"})

    assert view.invite_form is None
    form_cls.assert_not_called()


def test_c2_branch_L103_to_L105_false_bound_and_unbound(monkeypatch):
    """Phủ nhánh L103->L105 (Sai) cho cả is_bound=True và is_bound=False."""
    bound_sentinel = object()
    unbound_sentinel = object()
    form_cls = MagicMock(side_effect=[bound_sentinel, unbound_sentinel])
    monkeypatch.setattr(organiser_views, "TeamInviteForm", form_cls)

    post_data = {"form": "invite"}
    view_bound = TeamView()
    view_bound.action = "update"
    view_bound.object = SimpleNamespace(pk=1)
    view_bound.request = SimpleNamespace(method="POST", POST=post_data)
    assert view_bound.invite_form is bound_sentinel

    view_unbound = TeamView()
    view_unbound.action = "detail"
    view_unbound.object = SimpleNamespace(pk=1)
    view_unbound.request = SimpleNamespace(method="GET", POST={})
    assert view_unbound.invite_form is unbound_sentinel

    assert form_cls.call_args_list[0].args == (post_data,)
    assert form_cls.call_args_list[0].kwargs == {"prefix": "invite"}
    assert form_cls.call_args_list[1].args == (None,)
    assert form_cls.call_args_list[1].kwargs == {"prefix": "invite"}
```
