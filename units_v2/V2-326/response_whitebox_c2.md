# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-326` (`RecoverView.form_valid`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/auth.py` (dòng 138–144)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_326_RecoverView_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-326-WB-01 | `START → 1 → 3 → EXIT` | L139→L143 (Sai) |
| P2 | V2-326-WB-02 | `START → 1 → 2 → EXIT` | L139→L142 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-326-WB-01 | P1 | `test_v2_326_c2_branch_false_change_password_succeeds` | msg_success = MagicMock(); view = RecoverView.__new__(RecoverView); view.kwargs = {'token': 'ok'} (+3 thiết lập) | assert view.form_valid(form) == 'OK'; msg_success.assert_called_once_with(view.request, phrases.cfp.auth_reset_success); view.token_invalid.assert_not_called() | L139→L143 (Sai) | Pass |
| V2-326-WB-02 | P2 | `test_v2_326_c2_branch_true_change_password_fails` | msg_success = MagicMock(); view = RecoverView.__new__(RecoverView); view.kwargs = {'token': 'expired'} (+3 thiết lập) | assert view.form_valid(form) == 'INVALID'; view.token_invalid.assert_called_once_with(); msg_success.assert_not_called() | L139→L142 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_326_RecoverView_form_valid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_326_RecoverView_form_valid.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.common.text.phrases import phrases
from pretalx.orga.views import auth as auth_module
from pretalx.orga.views.auth import RecoverView


def test_v2_326_c2_branch_true_change_password_fails(monkeypatch):
    """Phủ nhánh L139->L142 (True): change_password_after_reset trả về False."""
    monkeypatch.setattr(auth_module, "change_password_after_reset", MagicMock(return_value=False))
    msg_success = MagicMock()
    monkeypatch.setattr(auth_module.messages, "success", msg_success)

    view = RecoverView.__new__(RecoverView)
    view.kwargs = {"token": "expired"}
    view.request = SimpleNamespace()
    view.token_invalid = MagicMock(return_value="INVALID")
    form = SimpleNamespace(cleaned_data={"password": "pw"})

    assert view.form_valid(form) == "INVALID"
    view.token_invalid.assert_called_once_with()
    msg_success.assert_not_called()


def test_v2_326_c2_branch_false_change_password_succeeds(monkeypatch):
    """Phủ nhánh L139->L143 (False): change_password_after_reset trả về True."""
    monkeypatch.setattr(auth_module, "change_password_after_reset", MagicMock(return_value=True))
    msg_success = MagicMock()
    monkeypatch.setattr(auth_module.messages, "success", msg_success)
    monkeypatch.setattr(RecoverView.__mro__[1], "form_valid", MagicMock(return_value="OK"))

    view = RecoverView.__new__(RecoverView)
    view.kwargs = {"token": "ok"}
    view.request = SimpleNamespace()
    view.token_invalid = MagicMock()
    form = SimpleNamespace(cleaned_data={"password": "pw"})

    assert view.form_valid(form) == "OK"
    msg_success.assert_called_once_with(view.request, phrases.cfp.auth_reset_success)
    view.token_invalid.assert_not_called()
```
