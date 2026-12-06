# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-322` (`AdminUserView.get_context_data`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/admin.py` (dòng 196–215)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_322_AdminUserView_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-322-WB-01 | `START → 1 → 3 → EXIT` | L198→L215 (Sai) |
| P2 | V2-322-WB-02 | `START → 1 → 2 → 3 → EXIT` | L198→L199 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-322-WB-01 | P1 | `test_v2_322_c2_branch_false_non_detail` | parent_cls = AdminUserView.__mro__[1]; pending_mock = MagicMock(); view = AdminUserView.__new__(AdminUserView) (+2 thiết lập) | assert result == {'parent': 1}; pending_mock.assert_not_called() | L198→L215 (Sai) | Pass |
| V2-322-WB-02 | P2 | `test_v2_322_c2_branch_true_detail` | parent_cls = AdminUserView.__mro__[1]; filtered_qs = MagicMock(); filtered_qs.select_related.return_value = ['s1'] (+11 thiết lập) | assert result['parent'] == 1; assert result['pending_email_expired'] is False; assert result['teams'] == ['t1'] (+4 assert) | L198→L199 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_322_AdminUserView_get_context_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_322_AdminUserView_get_context_data.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.views import admin as admin_module
from pretalx.orga.views.admin import AdminUserView


def test_v2_322_c2_branch_true_detail(monkeypatch):
    """Phủ nhánh L198->L199 (True): self.action == 'detail'."""
    parent_cls = AdminUserView.__mro__[1]
    monkeypatch.setattr(parent_cls, "get_context_data", lambda self, **kw: {"parent": 1})
    monkeypatch.setattr(admin_module, "pending_email_expired", MagicMock(return_value=False))

    filtered_qs = MagicMock()
    filtered_qs.select_related.return_value = ["s1"]
    unscoped_qs = MagicMock()
    unscoped_qs.filter.return_value = filtered_qs
    sub_objects = MagicMock()
    sub_objects.with_scopes_disabled.return_value = unscoped_qs
    monkeypatch.setattr(admin_module, "Submission", SimpleNamespace(objects=sub_objects))

    teams_mgr = MagicMock()
    teams_mgr.prefetch_related.return_value = ["t1"]
    view = AdminUserView.__new__(AdminUserView)
    view.action = "detail"
    view.object = SimpleNamespace(teams=teams_mgr)
    view.history_tablist = {"log": "Log"}

    result = view.get_context_data()

    assert result["parent"] == 1
    assert result["pending_email_expired"] is False
    assert result["teams"] == ["t1"]
    assert result["submissions"] == ["s1"]
    assert result["history_with_objects"] is True
    assert result["history_show_event"] is True
    assert "log" in result["tablist"]


def test_v2_322_c2_branch_false_non_detail(monkeypatch):
    """Phủ nhánh L198->L215 (False): self.action != 'detail'."""
    parent_cls = AdminUserView.__mro__[1]
    monkeypatch.setattr(parent_cls, "get_context_data", lambda self, **kw: {"parent": 1})
    pending_mock = MagicMock()
    monkeypatch.setattr(admin_module, "pending_email_expired", pending_mock)

    view = AdminUserView.__new__(AdminUserView)
    view.action = "update"

    result = view.get_context_data()

    assert result == {"parent": 1}
    pending_mock.assert_not_called()
```
