# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-323` (`AdminUserVerificationView.post`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/admin.py` (dòng 234–245)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_323_AdminUserVerificationView_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-323-WB-01 | `START → 1 → 2 → 4 → EXIT` | L237→L241 (Đúng) |
| P2 | V2-323-WB-02 | `START → 1 → 3 → 4 → EXIT` | L237→L244 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-323-WB-01 | P1 | `test_v2_323_c2_branch_true_valid_state` | user = SimpleNamespace(code='U1'); set_state = MagicMock(); msg_success = MagicMock() (+3 thiết lập) | assert AdminUserVerificationView.post(SimpleNamespace(), request, code='U1') == 'REDIRECT'; set_state.assert_called_once_with(user, EmailVerificationState.VERIFIED, actor=actor); msg_success.assert_called_once_with(requ… | L237→L241 (Đúng) | Pass |
| V2-323-WB-02 | P2 | `test_v2_323_c2_branch_false_invalid_state` | user = SimpleNamespace(code='U1'); set_state = MagicMock(); msg_success = MagicMock() (+2 thiết lập) | assert AdminUserVerificationView.post(SimpleNamespace(), request, code='U1') == 'REDIRECT'; set_state.assert_not_called(); msg_success.assert_not_called() (+1 assert) | L237→L244 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_323_AdminUserVerificationView_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_323_AdminUserVerificationView_post.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.common.text.phrases import phrases
from pretalx.orga.views import admin as admin_module
from pretalx.orga.views.admin import AdminUserVerificationView
from pretalx.person.enums import EmailVerificationState


def test_v2_323_c2_branch_true_valid_state(monkeypatch):
    """Phủ nhánh L237->L241 (True): state hợp lệ (VERIFIED)."""
    user = SimpleNamespace(code="U1")
    monkeypatch.setattr(admin_module, "get_object_or_404", MagicMock(return_value=user))
    set_state = MagicMock()
    monkeypatch.setattr(admin_module, "set_verification_state", set_state)
    msg_success = MagicMock()
    msg_error = MagicMock()
    monkeypatch.setattr(admin_module.messages, "success", msg_success)
    monkeypatch.setattr(admin_module.messages, "error", msg_error)
    monkeypatch.setattr(admin_module, "reverse", MagicMock(return_value="/u/U1"))
    monkeypatch.setattr(admin_module, "redirect", MagicMock(return_value="REDIRECT"))

    actor = SimpleNamespace(pk=1)
    request = SimpleNamespace(POST={"state": EmailVerificationState.VERIFIED}, user=actor)

    assert AdminUserVerificationView.post(SimpleNamespace(), request, code="U1") == "REDIRECT"
    set_state.assert_called_once_with(user, EmailVerificationState.VERIFIED, actor=actor)
    msg_success.assert_called_once_with(request, phrases.base.saved)
    msg_error.assert_not_called()


def test_v2_323_c2_branch_false_invalid_state(monkeypatch):
    """Phủ nhánh L237->L244 (False): state không hợp lệ."""
    user = SimpleNamespace(code="U1")
    monkeypatch.setattr(admin_module, "get_object_or_404", MagicMock(return_value=user))
    set_state = MagicMock()
    monkeypatch.setattr(admin_module, "set_verification_state", set_state)
    msg_success = MagicMock()
    msg_error = MagicMock()
    monkeypatch.setattr(admin_module.messages, "success", msg_success)
    monkeypatch.setattr(admin_module.messages, "error", msg_error)
    monkeypatch.setattr(admin_module, "reverse", MagicMock(return_value="/u/U1"))
    monkeypatch.setattr(admin_module, "redirect", MagicMock(return_value="REDIRECT"))

    request = SimpleNamespace(POST={"state": "unknown"}, user=SimpleNamespace(pk=1))

    assert AdminUserVerificationView.post(SimpleNamespace(), request, code="U1") == "REDIRECT"
    set_state.assert_not_called()
    msg_success.assert_not_called()
    msg_error.assert_called_once_with(request, phrases.base.error_saving_changes)
```
