# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-363` (`SpeakerLoginInfoForm.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 151–173)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_363_SpeakerLoginInfoForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-363-WB-01 | `START → 1 → 2 → 3 → EXIT` | L156→L157 (Đúng) |
| P2 | V2-363-WB-02 | `START → 1 → 3 → EXIT` | L156→L161 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-363-WB-01 | P1 | `test_V2_363_c2_email_not_disabled` | speaker = SimpleNamespace(email='s@ex.com', user=SimpleNamespace(email='u@ex.com'), event…; form = SpeakerLoginInfoForm(speaker=speaker) | assert 'Used to log in' in str(form.fields['email'].help_text); assert form.fields['old_password'].required is False; assert form.fields['contact_email'].widget.attrs['placeholder'] == 'u@ex.com' | L156→L157 (Đúng) | Pass |
| V2-363-WB-02 | P2 | `test_V2_363_c2_email_disabled` | speaker = SimpleNamespace(email='s@ex.com', user=SimpleNamespace(email='u@ex.com'), event…; form = SpeakerLoginInfoForm(speaker=speaker) | assert form.fields['email'].help_text == 'parent_help'; assert form.fields['old_password'].required is False; assert form.fields['contact_email'].widget.attrs['placeholder'] == 'u@ex.com' | L156→L161 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_363_SpeakerLoginInfoForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_363_SpeakerLoginInfoForm___init.py
# V2-363 (SpeakerLoginInfoForm.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.person.interfaces.forms.auth import LoginInfoForm, SpeakerLoginInfoForm


pytestmark = pytest.mark.unit


def _make_parent_stub(email_disabled):
    def fake_init(self, *args, user=None, **kwargs):
        self.user = user
        self.fields = {
            "email": SimpleNamespace(disabled=email_disabled, help_text="parent_help"),
            "old_password": SimpleNamespace(required=True, help_text=""),
            "contact_email": SimpleNamespace(
                widget=SimpleNamespace(attrs={}),
                help_text="",
            ),
        }

    return fake_init


def test_V2_363_c2_email_not_disabled(monkeypatch):
    """Phủ nhánh L156->L157 (Đúng): not self.fields['email'].disabled."""
    monkeypatch.setattr(LoginInfoForm, "__init__", _make_parent_stub(email_disabled=False))
    speaker = SimpleNamespace(
        email="s@ex.com",
        user=SimpleNamespace(email="u@ex.com"),
        event=SimpleNamespace(slug="ev"),
    )

    form = SpeakerLoginInfoForm(speaker=speaker)

    assert "Used to log in" in str(form.fields["email"].help_text)
    assert form.fields["old_password"].required is False
    assert form.fields["contact_email"].widget.attrs["placeholder"] == "u@ex.com"


def test_V2_363_c2_email_disabled(monkeypatch):
    """Phủ nhánh L156->L161 (Sai): self.fields['email'].disabled == True."""
    monkeypatch.setattr(LoginInfoForm, "__init__", _make_parent_stub(email_disabled=True))
    speaker = SimpleNamespace(
        email="s@ex.com",
        user=SimpleNamespace(email="u@ex.com"),
        event=SimpleNamespace(slug="ev"),
    )

    form = SpeakerLoginInfoForm(speaker=speaker)

    assert form.fields["email"].help_text == "parent_help"
    assert form.fields["old_password"].required is False
    assert form.fields["contact_email"].widget.attrs["placeholder"] == "u@ex.com"
```
