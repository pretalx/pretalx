# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-185` (`SpeakerProfileForm.save`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 159–173)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_185_SpeakerProfileForm_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-185-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → EXIT` | L162→L163 (Đúng); L166→L167 (Đúng) |
| P2 | V2-185-WB-02 | `START → 1 → 3 → 5 → EXIT` | L162→L166 (Sai); L166→L170 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-185-WB-01 | P1 | `test_V2_185_C2_01_both_fields_present_true_true` | avatar_field = SimpleNamespace(save=MagicMock()); avail_field = SimpleNamespace(save=MagicMock()); form, super_save, apply_stub = _setup_form(monkeypatch, fields={'avatar': avatar_field, '… (+1 thiết lập) | assert result is form.instance; assert form.instance.name == 'Alice'; super_save.assert_called_once_with(commit=False) (+3 assert) | L162→L163 (Đúng); L166→L167 (Đúng) | Pass |
| V2-185-WB-02 | P2 | `test_V2_185_C2_02_neither_field_present_false_false` | form, super_save, apply_stub = _setup_form(monkeypatch, fields={}, cleaned_data={'name': …; result = form.save() | assert result is form.instance; assert form.instance.name == 'Bob'; super_save.assert_called_once_with() (+1 assert) | L162→L166 (Sai); L166→L170 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_185_SpeakerProfileForm_save.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_185_SpeakerProfileForm_save.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from django import forms
from django.db import transaction

from pretalx.person.interfaces.forms import profile as profile_forms
from pretalx.person.interfaces.forms.profile import SpeakerProfileForm


def _setup_form(monkeypatch, *, fields, cleaned_data):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *exc: False)

    super_save = MagicMock()
    monkeypatch.setattr(forms.ModelForm, "save", super_save)

    apply_stub = MagicMock()
    monkeypatch.setattr(profile_forms, "apply_speaker_profile_changes", apply_stub)

    form = SpeakerProfileForm.__new__(SpeakerProfileForm)
    form.instance = SimpleNamespace(name=None)
    form.user = SimpleNamespace(pk=1)
    form.fields = fields
    form.cleaned_data = cleaned_data
    form.changed_data = ["name"]
    form.initial = {"email": "old@example.com"}
    return form, super_save, apply_stub


def test_V2_185_C2_01_both_fields_present_true_true(monkeypatch):
    """Phủ nhánh L162→L163 (True) và L166→L167 (True)."""
    avatar_field = SimpleNamespace(save=MagicMock())
    avail_field = SimpleNamespace(save=MagicMock())
    form, super_save, apply_stub = _setup_form(
        monkeypatch,
        fields={"avatar": avatar_field, "availabilities": avail_field},
        cleaned_data={"name": "Alice", "avatar": "av.png", "availabilities": ["t1"]},
    )

    result = form.save(commit=False)

    assert result is form.instance
    assert form.instance.name == "Alice"
    super_save.assert_called_once_with(commit=False)
    avatar_field.save.assert_called_once_with(form.instance, form.user, "av.png")
    avail_field.save.assert_called_once_with(form.instance, ["t1"])
    apply_stub.assert_called_once_with(form.instance, ["name"], old_email="old@example.com")


def test_V2_185_C2_02_neither_field_present_false_false(monkeypatch):
    """Phủ nhánh L162→L166 (False) và L166→L170 (False)."""
    form, super_save, apply_stub = _setup_form(
        monkeypatch,
        fields={},
        cleaned_data={"name": "Bob"},
    )

    result = form.save()

    assert result is form.instance
    assert form.instance.name == "Bob"
    super_save.assert_called_once_with()
    apply_stub.assert_called_once_with(form.instance, ["name"], old_email="old@example.com")
```
