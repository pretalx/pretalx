# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-172` (`send_transient`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/mail/domain/send.py` (dòng 111–153)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_172_send_transient.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-172-WB-01 | `START → 1 → 2 → EXIT` | L124→L125 (Đúng) |
| P2 | V2-172-WB-02 | `START → 1 → 3 → 4 → EXIT` | L124→L127 (Sai); L130→L131 (Đúng) |
| P3 | V2-172-WB-03 | `START → 1 → 3 → 5 → 7 → EXIT` | L124→L127 (Sai); L130→L133 (Sai) |
| P4 | V2-172-WB-04 | `START → 1 → 3 → 5 → 6 → EXIT` | L124→L127 (Sai); L130→L133 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-172-WB-01 | P1 | `test_c2_branch_persisted_mail` | send_domain.send_transient(_make_mail(adding=False)) | Ném ngoại lệ (pytest.raises(RuntimeError)) | L124→L125 (Đúng) | Pass |
| V2-172-WB-02 | P2 | `test_c2_branch_empty_recipients` | _stub_all(monkeypatch, lambda **kw: None, recipients=()); send_domain.send_transient(_make_mail(adding=True, to='')) | Ném ngoại lệ (pytest.raises(ValueError)) | L124→L127 (Sai); L130→L131 (Đúng) | Pass |
| V2-172-WB-03 | P3 | `test_c2_branch_success_paths` | calls = []; _stub_all(monkeypatch, lambda **kw: calls.append(kw)); m1 = _make_mail(event=SimpleNamespace(pk=5)) (+3 thiết lập) | assert calls[0]['kwargs']['event_id'] == 5; assert m1.state == QueuedMailStates.SENT; assert calls[1]['kwargs']['event_id'] is None (+1 assert) | L124→L127 (Sai); L130→L133 (Sai) | Pass |
| V2-172-WB-04 | P4 | `test_c2_branch_broker_exceptions` | logged = []; _stub_all(monkeypatch, raise_os); m1 = _make_mail() (+4 thiết lập) | assert m1.sent is None; assert m2.sent is None; assert len(logged) == 2 | L124→L127 (Sai); L130→L133 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_172_send_transient.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_172_send_transient.py
# V2-172 (send_transient) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from kombu.exceptions import OperationalError
from pretalx.mail.domain import send as send_domain
from pretalx.mail.enums import QueuedMailStates

pytestmark = pytest.mark.unit


def _make_mail(*, adding=True, to="user@example.com", event=None):
    return SimpleNamespace(
        _state=SimpleNamespace(adding=adding),
        subject="Sub",
        prefixed_subject="[Ev] Sub",
        text="Txt",
        text_html="<p>Txt</p>",
        to=to,
        reply_to="",
        cc="",
        bcc="",
        attachments=[],
        event=event,
        sent=None,
        state=QueuedMailStates.DRAFT,
    )


def _stub_all(monkeypatch, apply_async_fn, recipients=("user@example.com",)):
    monkeypatch.setattr(send_domain, "assert_rendered", lambda *a, **kw: None)
    monkeypatch.setattr(
        send_domain, "to_recipients", lambda raw: list(recipients) if raw else []
    )
    monkeypatch.setattr(send_domain, "delivery_text", lambda m: "body")
    monkeypatch.setattr(send_domain, "delivery_html", lambda m: "html")
    monkeypatch.setattr(
        send_domain.mail_tasks,
        "task_send_transient",
        SimpleNamespace(apply_async=apply_async_fn),
    )


def test_c2_branch_persisted_mail():
    # Phủ nhánh 1: L124->L125 (not mail._state.adding Đúng)
    with pytest.raises(RuntimeError):
        send_domain.send_transient(_make_mail(adding=False))


def test_c2_branch_empty_recipients(monkeypatch):
    # Phủ nhánh 2: L124->L127 (Sai) và nhánh 3: L130->L131 (not recipients Đúng)
    _stub_all(monkeypatch, lambda **kw: None, recipients=())
    with pytest.raises(ValueError):
        send_domain.send_transient(_make_mail(adding=True, to=""))


def test_c2_branch_success_paths(monkeypatch):
    # Phủ nhánh 2: L124->L127 (Sai), nhánh 4: L130->L133 (Sai), force_global_backend False/True
    calls = []
    _stub_all(monkeypatch, lambda **kw: calls.append(kw))
    m1 = _make_mail(event=SimpleNamespace(pk=5))
    send_domain.send_transient(m1, force_global_backend=False)
    assert calls[0]["kwargs"]["event_id"] == 5
    assert m1.state == QueuedMailStates.SENT

    m2 = _make_mail(event=SimpleNamespace(pk=5))
    send_domain.send_transient(m2, force_global_backend=True)
    assert calls[1]["kwargs"]["event_id"] is None
    assert m2.state == QueuedMailStates.SENT


def test_c2_branch_broker_exceptions(monkeypatch):
    # Phủ nhánh except L149-151 cho cả OSError và OperationalError
    logged = []
    monkeypatch.setattr(send_domain.logger, "exception", lambda *a: logged.append(a))

    def raise_os(**kw):
        raise OSError("conn refused")

    _stub_all(monkeypatch, raise_os)
    m1 = _make_mail()
    send_domain.send_transient(m1)
    assert m1.sent is None

    def raise_op(**kw):
        raise OperationalError("kombu error")

    _stub_all(monkeypatch, raise_op)
    m2 = _make_mail()
    send_domain.send_transient(m2)
    assert m2.sent is None
    assert len(logged) == 2
```
