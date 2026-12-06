# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-034` (`MailSettingsForm.clean`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/mail/interfaces/forms/config.py` (dòng 92–146)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_034_MailSettingsForm_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 19`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)
- Số ca kiểm thử thực tế: **6 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-034-WB-01 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → EXIT` | L95→L100 (Sai); L100→L104 (Sai); L104→L105 (Đúng); L111→L112 (Đúng); L120→L121 (Đúng); L137→thoát hàm (Sai) |
| P2 | V2-034-WB-02 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 12 → EXIT` | L95→L100 (Sai); L100→L104 (Sai); L104→L111 (Sai); L111→L120 (Sai); L120→L129 (Sai); L137→L138 (Đúng) |
| P3 | V2-034-WB-03 | `START → 1 → 3 → 5 → 7 → 9 → 11 → EXIT` | L95→L100 (Sai); L100→L104 (Sai); L104→L111 (Sai); L111→L120 (Sai); L120→L129 (Sai); L137→thoát hàm (Sai) |
| P4 | V2-034-WB-04 | `START → 1 → 3 → 5 → 7 → 9 → 11 → EXIT` | L95→L100 (Sai); L100→L104 (Sai); L104→L111 (Sai); L111→L120 (Sai); L120→L129 (Sai); L137→thoát hàm (Sai) |
| P5 | V2-034-WB-05 | `START → 1 → 3 → 5 → 7 → 9 → 11 → EXIT` | L95→L100 (Sai); L100→L104 (Sai); L104→L111 (Sai); L111→L120 (Sai); L120→L129 (Sai); L137→thoát hàm (Sai) |
| P6 | V2-034-WB-06 | `START → 1 → 2 → 3 → 4 → EXIT` | L95→L98 (Đúng); L100→L102 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-034-WB-01 | P1 | `test_mail_settings_form_clean_reports_missing_host_mail_from_and_both_tls_ssl` | form = _make_settings_form(monkeypatch, initial_password='stored'); errors = []; form.cleaned_data = {'smtp_password': 'new', 'smtp_username': 'user', 'smtp_use_custom': … (+1 thiết lập) | assert [field for field, _ in errors] == ['smtp_host', 'mail_from', 'smtp_use_tls'] | L95→L100 (Sai); L100→L104 (Sai); L104→L105 (Đúng); L111→L112 (Đúng); L120→L121 (Đúng); L137→thoát hàm (Sai) | Pass |
| V2-034-WB-02 | P2 | `test_mail_settings_form_clean_requires_encryption_for_non_localhost` | form = _make_settings_form(monkeypatch); errors = []; form.cleaned_data = {'smtp_password': 'new', 'smtp_username': '', 'smtp_use_custom': True… (+1 thiết lập) | assert [field for field, _ in errors] == ['smtp_host'] | L95→L100 (Sai); L100→L104 (Sai); L104→L111 (Sai); L111→L120 (Sai); L120→L129 (Sai); L137→L138 (Đúng) | Pass |
| V2-034-WB-03 | P3 | `test_mail_settings_form_clean_allows_localhost_or_encrypted_remote[localhost-False-False]` | Tham số (host, use_tls, use_ssl) = ('localhost', False, False); form = _make_settings_form(monkeypatch); errors = []; form.cleaned_data = {'smtp_password': '', 'smtp_username': '', 'smtp_use_custom': True, '… (+1 thiết … | assert errors == [] | L95→L100 (Sai); L100→L104 (Sai); L104→L111 (Sai); L111→L120 (Sai); L120→L129 (Sai); L137→thoát hàm (Sai) | Pass |
| V2-034-WB-04 | P4 | `test_mail_settings_form_clean_allows_localhost_or_encrypted_remote[smtp.example.com-True-False]` | Tham số (host, use_tls, use_ssl) = ('smtp.example.com', True, False); form = _make_settings_form(monkeypatch); errors = []; form.cleaned_data = {'smtp_password': '', 'smtp_username': '', 'smtp_use_custom': True, '… (+1 … | assert errors == [] | L95→L100 (Sai); L100→L104 (Sai); L104→L111 (Sai); L111→L120 (Sai); L120→L129 (Sai); L137→thoát hàm (Sai) | Pass |
| V2-034-WB-05 | P5 | `test_mail_settings_form_clean_allows_localhost_or_encrypted_remote[smtp.example.com-False-True]` | Tham số (host, use_tls, use_ssl) = ('smtp.example.com', False, True); form = _make_settings_form(monkeypatch); errors = []; form.cleaned_data = {'smtp_password': '', 'smtp_username': '', 'smtp_use_custom': True, '… (+1 … | assert errors == [] | L95→L100 (Sai); L100→L104 (Sai); L104→L111 (Sai); L111→L120 (Sai); L120→L129 (Sai); L137→thoát hàm (Sai) | Pass |
| V2-034-WB-06 | P6 | `test_mail_settings_form_clean_restores_empty_password_when_username_present` | form = _make_settings_form(monkeypatch, initial_password='stored'); form.cleaned_data = {'smtp_password': '', 'smtp_username': 'user', 'smtp_use_custom': Fal…; result = form.clean() | assert result['smtp_password'] == 'stored' | L95→L98 (Đúng); L100→L102 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_034_MailSettingsForm_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_034_MailSettingsForm_clean.py
# U079 (MailSettingsForm.clean) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.forms.mixins import ReadOnlyFlag
from pretalx.mail.interfaces.forms.config import (
    ENCRYPTED_PASSWORD_PLACEHOLDER,
    MailSettingsForm,
)


pytestmark = pytest.mark.unit

def _make_settings_form(monkeypatch, *, initial_password=None):
    def fake_super_init(self, *args, **kwargs):
        self.fields = {
            "smtp_password": SimpleNamespace(initial=initial_password),
            "smtp_host": SimpleNamespace(error_messages={"required": "Host required"}),
        }
        self._errors = {}

    monkeypatch.setattr(ReadOnlyFlag, "__init__", fake_super_init)
    return MailSettingsForm()


def test_mail_settings_form_clean_restores_empty_password_when_username_present(
    monkeypatch,
):
    form = _make_settings_form(monkeypatch, initial_password="stored")
    form.cleaned_data = {
        "smtp_password": "",
        "smtp_username": "user",
        "smtp_use_custom": False,
    }

    result = form.clean()

    assert result["smtp_password"] == "stored"


def test_mail_settings_form_clean_reports_missing_host_mail_from_and_both_tls_ssl(
    monkeypatch,
):
    form = _make_settings_form(monkeypatch, initial_password="stored")
    errors = []
    monkeypatch.setattr(form, "add_error", lambda field, err: errors.append((field, err)))
    form.cleaned_data = {
        "smtp_password": "new",
        "smtp_username": "user",
        "smtp_use_custom": True,
        "smtp_host": "",
        "mail_from": "",
        "smtp_use_tls": True,
        "smtp_use_ssl": True,
    }

    form.clean()

    assert [field for field, _ in errors] == [
        "smtp_host",
        "mail_from",
        "smtp_use_tls",
    ]


def test_mail_settings_form_clean_requires_encryption_for_non_localhost(monkeypatch):
    form = _make_settings_form(monkeypatch)
    errors = []
    monkeypatch.setattr(form, "add_error", lambda field, err: errors.append((field, err)))
    form.cleaned_data = {
        "smtp_password": "new",
        "smtp_username": "",
        "smtp_use_custom": True,
        "smtp_host": "smtp.example.com",
        "mail_from": "noreply@example.com",
        "smtp_use_tls": False,
        "smtp_use_ssl": False,
    }

    form.clean()

    assert [field for field, _ in errors] == ["smtp_host"]


@pytest.mark.parametrize(
    ("host", "use_tls", "use_ssl"),
    (
        ("localhost", False, False),
        ("smtp.example.com", True, False),
        ("smtp.example.com", False, True),
    ),
)
def test_mail_settings_form_clean_allows_localhost_or_encrypted_remote(
    monkeypatch, host, use_tls, use_ssl
):
    form = _make_settings_form(monkeypatch)
    errors = []
    monkeypatch.setattr(form, "add_error", lambda field, err: errors.append((field, err)))
    form.cleaned_data = {
        "smtp_password": "",
        "smtp_username": "",
        "smtp_use_custom": True,
        "smtp_host": host,
        "mail_from": "noreply@example.com",
        "smtp_use_tls": use_tls,
        "smtp_use_ssl": use_ssl,
    }

    form.clean()

    assert errors == []
```
