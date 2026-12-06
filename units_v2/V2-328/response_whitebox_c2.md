# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-328` (`SubmissionTypeView.delete_handler`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 651–665)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_328_SubmissionTypeView_delete_handler.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-328-WB-01 | `START → 1 → 3 → EXIT` | L652→L658 (Sai) |
| P2 | V2-328-WB-02 | `START → 1 → 3 → 4 → EXIT` | L652→L658 (Sai) |
| P3 | V2-328-WB-03 | `START → 1 → 2 → EXIT` | L652→L653 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-328-WB-01 | P1 | `test_v2_328_c2_branch_false_super_succeeds` | msg_error = MagicMock(); view = SubmissionTypeView.__new__(SubmissionTypeView); view.object = SimpleNamespace() (+2 thiết lập) | assert view.delete_handler(request) == 'SUPER_OK'; msg_error.assert_not_called(); view.delete_view.assert_not_called() | L652→L658 (Sai) | Pass |
| V2-328-WB-02 | P2 | `test_v2_328_c2_branch_except_protected_error` | msg_error = MagicMock(); view = SubmissionTypeView.__new__(SubmissionTypeView); view.object = SimpleNamespace() (+2 thiết lập) | assert view.delete_handler(request) == 'FALLBACK_VIEW'; msg_error.assert_called_once(); view.delete_view.assert_called_once_with(request) | L652→L658 (Sai) | Pass |
| V2-328-WB-03 | P3 | `test_v2_328_c2_branch_true_cannot_delete` | msg_error = MagicMock(); view = SubmissionTypeView.__new__(SubmissionTypeView); view.object = SimpleNamespace() (+2 thiết lập) | assert view.delete_handler(request) == 'DELETE_VIEW'; msg_error.assert_called_once(); view.delete_view.assert_called_once_with(request) | L652→L653 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_328_SubmissionTypeView_delete_handler.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_328_SubmissionTypeView_delete_handler.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from django.db.models.deletion import ProtectedError

from pretalx.orga.views import cfp as cfp_module
from pretalx.orga.views.cfp import SubmissionTypeView


def _parent_with_delete_handler():
    return next(
        cls for cls in SubmissionTypeView.__mro__[1:] if "delete_handler" in cls.__dict__
    )


def test_v2_328_c2_branch_true_cannot_delete(monkeypatch):
    """Phủ nhánh L652->L653 (True): can_delete_submission_type trả về False."""
    monkeypatch.setattr(cfp_module, "can_delete_submission_type", MagicMock(return_value=False))
    msg_error = MagicMock()
    monkeypatch.setattr(cfp_module.messages, "error", msg_error)

    view = SubmissionTypeView.__new__(SubmissionTypeView)
    view.object = SimpleNamespace()
    view.delete_view = MagicMock(return_value="DELETE_VIEW")
    request = SimpleNamespace()

    assert view.delete_handler(request) == "DELETE_VIEW"
    msg_error.assert_called_once()
    view.delete_view.assert_called_once_with(request)


def test_v2_328_c2_branch_false_super_succeeds(monkeypatch):
    """Phủ nhánh L652->L658 (False) bình thường: super().delete_handler thành công."""
    monkeypatch.setattr(cfp_module, "can_delete_submission_type", MagicMock(return_value=True))
    msg_error = MagicMock()
    monkeypatch.setattr(cfp_module.messages, "error", msg_error)
    monkeypatch.setattr(
        _parent_with_delete_handler(), "delete_handler", MagicMock(return_value="SUPER_OK")
    )

    view = SubmissionTypeView.__new__(SubmissionTypeView)
    view.object = SimpleNamespace()
    view.delete_view = MagicMock()
    request = SimpleNamespace()

    assert view.delete_handler(request) == "SUPER_OK"
    msg_error.assert_not_called()
    view.delete_view.assert_not_called()


def test_v2_328_c2_branch_except_protected_error(monkeypatch):
    """Phủ nhánh except ProtectedError tại L660."""
    monkeypatch.setattr(cfp_module, "can_delete_submission_type", MagicMock(return_value=True))
    msg_error = MagicMock()
    monkeypatch.setattr(cfp_module.messages, "error", msg_error)
    monkeypatch.setattr(
        _parent_with_delete_handler(),
        "delete_handler",
        MagicMock(side_effect=ProtectedError("in use", set())),
    )

    view = SubmissionTypeView.__new__(SubmissionTypeView)
    view.object = SimpleNamespace()
    view.delete_view = MagicMock(return_value="FALLBACK_VIEW")
    request = SimpleNamespace()

    assert view.delete_handler(request) == "FALLBACK_VIEW"
    msg_error.assert_called_once()
    view.delete_view.assert_called_once_with(request)
```
