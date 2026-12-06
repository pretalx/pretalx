# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-302` (`deliver_payload`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/mail/domain/smtp.py` (dòng 202–238)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_302_deliver_payload.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-302-WB-01 | `START → 1 → 2 → EXIT` | L224→L225 (Đúng) |
| P2 | V2-302-WB-02 | `START → 1 → 3 → EXIT` | L224→L226 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-302-WB-01 | P1 | `test_deliver_payload_noops_when_filtered_empty` | settings.DEBUG = False; settings.MAILERS = {'default': {'BACKEND': 'django.core.mail.backends.smtp.EmailBackend'}}; called = [] (+1 thiết lập) | assert result is None; assert called == [] | L224→L225 (Đúng) | Pass |
| V2-302-WB-02 | P2 | `test_deliver_payload_builds_and_sends_message` | settings.DEBUG = True; sent = []; fake_backend = SimpleNamespace(send_messages=lambda msgs: sent.extend(msgs)) (+1 thiết lập) | assert sent == [{'to': ['user@example.org'], 'subject': 'Hi', 'body': 'Body', 'html': '<p>Body</p>', 'reply_t… | L224→L226 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_302_deliver_payload.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_302_deliver_payload.py
# U354 (deliver_payload) — Bộ test Hộp trắng (C2)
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


def test_deliver_payload_noops_when_filtered_empty(monkeypatch, settings):
    settings.DEBUG = False
    settings.MAILERS = {"default": {"BACKEND": "django.core.mail.backends.smtp.EmailBackend"}}

    called = []
    monkeypatch.setattr(mail_smtp, "resolve_envelope", lambda *args: called.append(args))

    result = deliver_payload(
        event=None,
        to="ignored@example.org",
        subject="S",
        body="B",
        html="<p>B</p>",
    )

    assert result is None
    assert called == []


def test_deliver_payload_builds_and_sends_message(monkeypatch, settings):
    settings.DEBUG = True
    sent = []
    fake_backend = SimpleNamespace(send_messages=lambda msgs: sent.extend(msgs))
    monkeypatch.setattr(
        mail_smtp,
        "resolve_envelope",
        lambda event, reply_to: ("Sender <s@x.org>", ["r@x.org"], fake_backend),
    )
    monkeypatch.setattr(mail_smtp, "build_message", lambda **kwargs: kwargs)

    deliver_payload(
        event=SimpleNamespace(pk=1),
        to="user@example.org",
        subject="Hi",
        body="Body",
        html="<p>Body</p>",
        reply_to="r@x.org",
        cc=["cc@x.org"],
        bcc=["bcc@x.org"],
        attachments=[],
    )

    assert sent == [
        {
            "to": ["user@example.org"],
            "subject": "Hi",
            "body": "Body",
            "html": "<p>Body</p>",
            "reply_to": ["r@x.org"],
            "sender": "Sender <s@x.org>",
            "cc": ["cc@x.org"],
            "bcc": ["bcc@x.org"],
            "attachments": [],
        }
    ]
```
