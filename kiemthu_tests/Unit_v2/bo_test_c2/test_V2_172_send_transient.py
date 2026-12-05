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
