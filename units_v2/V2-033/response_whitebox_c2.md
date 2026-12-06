# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-033` (`send_draft`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/mail/domain/send.py` (dòng 53–108)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_033_send_draft.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 22`, `V(G) = 8`, `C2 = 12/12 (100.0%)`)
- Số ca kiểm thử thực tế: **7 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-033-WB-01 | `START → 1 → 2 → EXIT` | L58→L59 (Đúng) |
| P2 | V2-033-WB-02 | `START → 1 → 3 → 4 → EXIT` | L58→L61 (Sai); L61→L62 (Đúng) |
| P3 | V2-033-WB-03 | `START → 1 → 3 → 4 → EXIT` | L58→L61 (Sai); L61→L62 (Đúng) |
| P4 | V2-033-WB-04 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 9 → 10 → EXIT ; START → 1 → 3 → 5 → 7 → 11 → 12 → EXIT` | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L72→L77 (Đúng); L77→L78 (Đúng) |
| P5 | V2-033-WB-05 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 10 → EXIT ; START → 1 → 3 → 5 → 7 → 11 → 12 → EXIT` | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L72→L77 (Đúng); L77→L80 (Sai) |
| P6 | V2-033-WB-06 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 10 → EXIT ; START → 1 → 3 → 5 → 7 → 11 → 12 → EXIT` | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L72→L77 (Đúng); L77→L80 (Sai) |
| P7 | V2-033-WB-07 | `START → 1 → 3 → 5 → 6 → 7 → 11 → 13 → 14 → EXIT ; START → 1 → 3 → 5 → 7 → 11 → 13 → EXIT` | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L69→L72 (Sai); L72→L82 (Sai); L107→L108 (Đúng); L107→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-033-WB-01 | P1 | `test_send_draft_requires_persisted_mail` | mail = _make_mail(adding=True); send_draft(mail) | Ném ngoại lệ (pytest.raises(RuntimeError, match='requires a persisted mail')) | L58→L59 (Đúng) | Pass |
| V2-033-WB-02 | P2 | `test_send_draft_rejects_already_sent_or_sending[sent]` | Tham số (state) = QueuedMailStates.SENT; mail = _make_mail(state=state); send_draft(mail) | Ném ngoại lệ (pytest.raises(ValidationError)) | L58→L61 (Sai); L61→L62 (Đúng) | Pass |
| V2-033-WB-03 | P3 | `test_send_draft_rejects_already_sent_or_sending[sending]` | Tham số (state) = QueuedMailStates.SENDING; mail = _make_mail(state=state); send_draft(mail) | Ném ngoại lệ (pytest.raises(ValidationError)) | L58→L61 (Sai); L61→L62 (Đúng) | Pass |
| V2-033-WB-04 | P4 | `test_send_draft_returns_early_when_pre_send_marks_sent_without_updating_state` | event = SimpleNamespace(pk=1); mail = _make_mail(event=event); apply_calls = [] (+1 thiết lập) | assert mail.state == QueuedMailStates.SENT; assert mail.saved_updates == [['state', 'sent']]; assert apply_calls == [] | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L72→L77 (Đúng); L77→L78 (Đúng) | Pass |
| V2-033-WB-05 | P5 | `test_send_draft_returns_early_when_pre_send_already_set_sent_or_sending[2025-01-01T00:00:00Z-sent]` | Tham số (sent_value, new_state) = ('2025-01-01T00:00:00Z', QueuedMailStates.SENT); event = SimpleNamespace(pk=1); mail = _make_mail(event=event); send_draft(mail) | assert mail.saved_updates == [] | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L72→L77 (Đúng); L77→L80 (Sai) | Pass |
| V2-033-WB-06 | P6 | `test_send_draft_returns_early_when_pre_send_already_set_sent_or_sending[None-sending]` | Tham số (sent_value, new_state) = (None, QueuedMailStates.SENDING); event = SimpleNamespace(pk=1); mail = _make_mail(event=event); send_draft(mail) | assert mail.saved_updates == [] | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L72→L77 (Đúng); L77→L80 (Sai) | Pass |
| V2-033-WB-07 | P7 | `test_send_draft_dispatches_logs_and_fires_post_send_with_and_without_event` | pre_calls = []; post_calls = []; apply_calls = [] (+7 thiết lập) | assert apply_calls == [{'args': [42], 'ignore_result': True}]; assert mail_with_event.logged == [('pretalx.mail.sent', {'person': requestor, 'orga': False, 'data': {'to_spe…; assert len(pre_calls) == 1 (+1 assert) | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L69→L72 (Sai); L72→L82 (Sai); L107→L108 (Đúng); L107→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_033_send_draft.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_033_send_draft.py
# U096 (send_draft) — Bộ test Hộp trắng (C2)
from contextlib import nullcontext
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from kombu.exceptions import OperationalError
from pretalx.mail.domain import send as mail_send
from pretalx.mail.domain.send import send_draft
from pretalx.mail.enums import QueuedMailStates


pytestmark = pytest.mark.unit

class _FakeSpeakersQuery:
    def __init__(self, speakers):
        self._speakers = speakers

    def select_related(self, *fields):
        return self._speakers

def _make_mail(
    *,
    adding=False,
    state=QueuedMailStates.DRAFT,
    event=None,
    sent=None,
    speakers=(),
):
    mail = SimpleNamespace(
        pk=42,
        _state=SimpleNamespace(adding=adding),
        state=state,
        event=event,
        sent=sent,
        error_data="old error",
        error_timestamp="old ts",
        to_speakers=_FakeSpeakersQuery(list(speakers)),
        saved_updates=[],
        failed_exc=None,
        logged=[],
    )
    mail.save = lambda *, update_fields=None: mail.saved_updates.append(update_fields)
    mail.mark_failed = lambda exc: setattr(mail, "failed_exc", exc)
    mail.log_action = lambda action, **kwargs: mail.logged.append((action, kwargs))
    return mail


def test_send_draft_requires_persisted_mail():
    mail = _make_mail(adding=True)

    with pytest.raises(RuntimeError, match="requires a persisted mail"):
        send_draft(mail)


@pytest.mark.parametrize("state", (QueuedMailStates.SENT, QueuedMailStates.SENDING))
def test_send_draft_rejects_already_sent_or_sending(state):
    mail = _make_mail(state=state)

    with pytest.raises(ValidationError):
        send_draft(mail)


def test_send_draft_returns_early_when_pre_send_marks_sent_without_updating_state(monkeypatch):
    event = SimpleNamespace(pk=1)
    mail = _make_mail(event=event)

    def fake_pre_send(*, sender, mail):
        mail.sent = "2025-01-01T00:00:00Z"

    monkeypatch.setattr(mail_send.transaction, "atomic", lambda: nullcontext())
    monkeypatch.setattr(
        mail_send,
        "queuedmail_pre_send",
        SimpleNamespace(send_robust=fake_pre_send),
    )
    apply_calls = []
    monkeypatch.setattr(
        mail_send.task_send_draft,
        "apply_async",
        lambda **kwargs: apply_calls.append(kwargs),
    )

    send_draft(mail)

    assert mail.state == QueuedMailStates.SENT
    assert mail.saved_updates == [["state", "sent"]]
    assert apply_calls == []


@pytest.mark.parametrize(
    ("sent_value", "new_state"),
    (
        ("2025-01-01T00:00:00Z", QueuedMailStates.SENT),
        (None, QueuedMailStates.SENDING),
    ),
)
def test_send_draft_returns_early_when_pre_send_already_set_sent_or_sending(
    monkeypatch, sent_value, new_state
):
    event = SimpleNamespace(pk=1)
    mail = _make_mail(event=event)

    def fake_pre_send(*, sender, mail):
        mail.sent = sent_value
        mail.state = new_state

    monkeypatch.setattr(mail_send.transaction, "atomic", lambda: nullcontext())
    monkeypatch.setattr(
        mail_send,
        "queuedmail_pre_send",
        SimpleNamespace(send_robust=fake_pre_send),
    )

    send_draft(mail)

    assert mail.saved_updates == []


def test_send_draft_dispatches_logs_and_fires_post_send_with_and_without_event(monkeypatch):
    monkeypatch.setattr(mail_send.transaction, "atomic", lambda: nullcontext())
    pre_calls = []
    post_calls = []
    monkeypatch.setattr(
        mail_send,
        "queuedmail_pre_send",
        SimpleNamespace(send_robust=lambda **kw: pre_calls.append(kw)),
    )
    monkeypatch.setattr(
        mail_send,
        "queuedmail_post_send",
        SimpleNamespace(send_robust=lambda **kw: post_calls.append(kw)),
    )
    apply_calls = []
    monkeypatch.setattr(
        mail_send.task_send_draft,
        "apply_async",
        lambda **kw: apply_calls.append(kw),
    )

    speaker = SimpleNamespace(pk=9, effective_email="ada@example.com")
    event = SimpleNamespace(pk=1)
    requestor = SimpleNamespace(pk=3)
    mail_with_event = _make_mail(event=event, speakers=[speaker])

    send_draft(mail_with_event, requestor=requestor, orga=False)

    assert apply_calls == [{"args": [42], "ignore_result": True}]
    assert mail_with_event.logged == [
        (
            "pretalx.mail.sent",
            {
                "person": requestor,
                "orga": False,
                "data": {"to_speakers": [(9, "ada@example.com")]},
            },
        )
    ]
    assert len(pre_calls) == 1
    assert len(post_calls) == 1

    mail_no_event = _make_mail(event=None)
    send_draft(mail_no_event)
    assert len(pre_calls) == 1
    assert len(post_calls) == 1
```
