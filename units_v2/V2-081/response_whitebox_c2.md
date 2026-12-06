# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-081` (`resolve_envelope`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/mail/domain/smtp.py` (dòng 102–127)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_081_resolve_envelope.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-081-WB-01 | `START → 1 → 3 → 4 → 5 → 7 → 8 → 9 → EXIT` | L112→L115 (Sai); L117→L118 (Đúng); L121→L123 (Sai); L123→L124 (Đúng) |
| P2 | V2-081-WB-02 | `START → 1 → 2 → EXIT` | L112→L113 (Đúng) |
| P3 | V2-081-WB-03 | `START → 1 → 3 → 4 → 5 → 7 → 9 → EXIT` | L112→L115 (Sai); L117→L118 (Đúng); L121→L123 (Sai); L123→L126 (Sai) |
| P4 | V2-081-WB-04 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 9 → EXIT` | L112→L115 (Sai); L117→L120 (Sai); L121→L122 (Đúng); L123→L124 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-081-WB-01 | P1 | `test_resolve_envelope_with_custom_smtp_empty_mail_from_and_event_reply_to` | settings.MAIL_FROM = 'global@pretalx.org'; event = _event(smtp_use_custom=True, mail_from='', reply_to='team@pycon.org'); sender, reply_to, _ = resolve_envelope(event, '') | assert sender == 'PyCon <global@pretalx.org>'; assert reply_to == ['PyCon <team@pycon.org>'] | L112→L115 (Sai); L117→L118 (Đúng); L121→L123 (Sai); L123→L124 (Đúng) | Pass |
| V2-081-WB-02 | P2 | `test_resolve_envelope_without_event` | settings.MAIL_FROM = 'noreply@pretalx.org'; sender, reply_to, backend = resolve_envelope(None, 'a@x.org,,b@x.org') | assert sender == 'pretalx <noreply@pretalx.org>'; assert reply_to == ['a@x.org', 'b@x.org']; assert backend == 'default-backend' | L112→L113 (Đúng) | Pass |
| V2-081-WB-03 | P3 | `test_resolve_envelope_with_event_custom_smtp_and_reply_to_list` | settings.MAIL_FROM = 'global@pretalx.org'; event = _event(smtp_use_custom=True, mail_from='custom@pycon.org'); sender, reply_to, backend = resolve_envelope(event, ['r1@pycon.org', '']) | assert sender == 'PyCon <custom@pycon.org>'; assert reply_to == ['r1@pycon.org']; assert backend == 'custom-backend' | L112→L115 (Sai); L117→L118 (Đúng); L121→L123 (Sai); L123→L126 (Sai) | Pass |
| V2-081-WB-04 | P4 | `test_resolve_envelope_with_event_falls_back_to_event_email_and_formats_str` | settings.MAIL_FROM = 'global@pretalx.org'; event = _event(smtp_use_custom=False, reply_to=''); sender, reply_to, backend = resolve_envelope(event, None) | assert sender == 'PyCon <global@pretalx.org>'; assert reply_to == ['PyCon <orga@pycon.org>']; assert backend == 'default-backend' | L112→L115 (Sai); L117→L120 (Sai); L121→L122 (Đúng); L123→L124 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_081_resolve_envelope.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_081_resolve_envelope.py
# U078 (resolve_envelope) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.mail.domain import smtp as mail_smtp
from pretalx.mail.domain.smtp import (
    deliver_payload,
    filter_recipients,
    mail_backend_for_event,
    resolve_envelope,
)


pytestmark = pytest.mark.unit

def _event(
    *,
    name="PyCon",
    email="orga@pycon.org",
    smtp_use_custom=False,
    smtp_host="smtp.custom.org",
    smtp_port=587,
    smtp_username="u",
    smtp_password="p",
    smtp_use_tls=True,
    smtp_use_ssl=False,
    mail_from="",
    reply_to="",
):
    return SimpleNamespace(
        name=name,
        email=email,
        mail_settings={
            "smtp_use_custom": smtp_use_custom,
            "smtp_host": smtp_host,
            "smtp_port": smtp_port,
            "smtp_username": smtp_username,
            "smtp_password": smtp_password,
            "smtp_use_tls": smtp_use_tls,
            "smtp_use_ssl": smtp_use_ssl,
            "mail_from": mail_from,
            "reply_to": reply_to,
        },
    )


def test_resolve_envelope_without_event(monkeypatch, settings):
    settings.MAIL_FROM = "noreply@pretalx.org"
    monkeypatch.setattr(mail_smtp, "mailers", SimpleNamespace(default="default-backend"))

    sender, reply_to, backend = resolve_envelope(None, "a@x.org,,b@x.org")

    assert sender == "pretalx <noreply@pretalx.org>"
    assert reply_to == ["a@x.org", "b@x.org"]
    assert backend == "default-backend"


def test_resolve_envelope_with_event_custom_smtp_and_reply_to_list(monkeypatch, settings):
    settings.MAIL_FROM = "global@pretalx.org"
    monkeypatch.setattr(mail_smtp, "mail_backend_for_event", lambda event: "custom-backend")
    event = _event(smtp_use_custom=True, mail_from="custom@pycon.org")

    sender, reply_to, backend = resolve_envelope(event, ["r1@pycon.org", ""])

    assert sender == "PyCon <custom@pycon.org>"
    assert reply_to == ["r1@pycon.org"]
    assert backend == "custom-backend"


def test_resolve_envelope_with_event_falls_back_to_event_email_and_formats_str(
    monkeypatch, settings
):
    settings.MAIL_FROM = "global@pretalx.org"
    monkeypatch.setattr(mail_smtp, "mail_backend_for_event", lambda event: "default-backend")
    event = _event(smtp_use_custom=False, reply_to="")

    sender, reply_to, backend = resolve_envelope(event, None)

    assert sender == "PyCon <global@pretalx.org>"
    assert reply_to == ["PyCon <orga@pycon.org>"]
    assert backend == "default-backend"


def test_resolve_envelope_with_custom_smtp_empty_mail_from_and_event_reply_to(
    monkeypatch, settings
):
    settings.MAIL_FROM = "global@pretalx.org"
    monkeypatch.setattr(mail_smtp, "mail_backend_for_event", lambda event: "custom-backend")
    event = _event(smtp_use_custom=True, mail_from="", reply_to="team@pycon.org")

    sender, reply_to, _ = resolve_envelope(event, "")

    assert sender == "PyCon <global@pretalx.org>"
    assert reply_to == ["PyCon <team@pycon.org>"]
```
