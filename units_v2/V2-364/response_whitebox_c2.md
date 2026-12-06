# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-364` (`SpeakerLoginInfoForm.save`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 203–209)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_364_SpeakerLoginInfoForm_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-364-WB-01 | `START → 1 → EXIT` | L205→thoát hàm (Sai) |
| P2 | V2-364-WB-02 | `START → 1 → 2 → EXIT` | L205→L206 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-364-WB-01 | P1 | `test_V2_364_c2_contact_email_not_changed` | parent_calls, apply_mock = _stub_deps(monkeypatch); form = object.__new__(SpeakerLoginInfoForm); form.__dict__['changed_data'] = [] (+3 thiết lập) | assert parent_calls == [form]; assert form.speaker.email == 'old@ex.com'; form.speaker.save.assert_not_called() (+1 assert) | L205→thoát hàm (Sai) | Pass |
| V2-364-WB-02 | P2 | `test_V2_364_c2_contact_email_changed` | parent_calls, apply_mock = _stub_deps(monkeypatch); form = object.__new__(SpeakerLoginInfoForm); form.__dict__['changed_data'] = ['contact_email'] (+3 thiết lập) | assert parent_calls == [form]; assert form.speaker.email == 'c@ex.com'; form.speaker.save.assert_called_once_with(update_fields=['email']) (+1 assert) | L205→L206 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_364_SpeakerLoginInfoForm_save.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_364_SpeakerLoginInfoForm_save.py
# V2-364 (SpeakerLoginInfoForm.save) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django.db import transaction
from pretalx.person.interfaces.forms import auth as auth_forms
from pretalx.person.interfaces.forms.auth import LoginInfoForm, SpeakerLoginInfoForm


pytestmark = pytest.mark.unit


def _stub_deps(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: None)
    parent_calls = []
    apply_mock = MagicMock()
    monkeypatch.setattr(LoginInfoForm, "save", lambda self: parent_calls.append(self))
    monkeypatch.setattr(auth_forms, "apply_speaker_profile_changes", apply_mock)
    return parent_calls, apply_mock


def test_V2_364_c2_contact_email_changed(monkeypatch):
    """Phủ nhánh L205->L206 (Đúng): 'contact_email' in self.changed_data."""
    parent_calls, apply_mock = _stub_deps(monkeypatch)
    form = object.__new__(SpeakerLoginInfoForm)
    form.__dict__["changed_data"] = ["contact_email"]
    form.cleaned_data = {"contact_email": "c@ex.com"}
    form.speaker = SimpleNamespace(email="old@ex.com", save=MagicMock())

    form.save()

    assert parent_calls == [form]
    assert form.speaker.email == "c@ex.com"
    form.speaker.save.assert_called_once_with(update_fields=["email"])
    apply_mock.assert_called_once_with(
        form.speaker, ["email"], old_email="old@ex.com"
    )


def test_V2_364_c2_contact_email_not_changed(monkeypatch):
    """Phủ nhánh L205->thoát hàm (Sai): 'contact_email' not in self.changed_data."""
    parent_calls, apply_mock = _stub_deps(monkeypatch)
    form = object.__new__(SpeakerLoginInfoForm)
    form.__dict__["changed_data"] = []
    form.cleaned_data = {}
    form.speaker = SimpleNamespace(email="old@ex.com", save=MagicMock())

    form.save()

    assert parent_calls == [form]
    assert form.speaker.email == "old@ex.com"
    form.speaker.save.assert_not_called()
    apply_mock.assert_not_called()
```
