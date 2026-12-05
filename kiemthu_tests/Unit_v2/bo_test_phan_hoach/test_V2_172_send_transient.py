"""V2-172 (send_transient) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `mail._state.adding`, `mail.to`, `force_global_backend` & `mail.event`, trạng thái broker (`apply_async`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-172 (send_transient) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from kombu.exceptions import OperationalError
from pretalx.mail.domain import send as send_domain
from pretalx.mail.enums import QueuedMailStates

pytestmark = pytest.mark.unit


def _make_mail(*, adding=True, to="a@example.com", event=None):
    return SimpleNamespace(
        _state=SimpleNamespace(adding=adding),
        subject="Hello",
        prefixed_subject="[Conf] Hello",
        text="Body",
        text_html="<p>Body</p>",
        to=to,
        reply_to="",
        cc="",
        bcc="",
        attachments=[],
        event=event,
        sent=None,
        state=QueuedMailStates.DRAFT,
    )


def _stub_deps(monkeypatch, apply_async_fn):
    monkeypatch.setattr(send_domain, "assert_rendered", lambda *a, **kw: None)
    monkeypatch.setattr(send_domain, "delivery_text", lambda m: m.text)
    monkeypatch.setattr(send_domain, "delivery_html", lambda m: m.text_html)
    monkeypatch.setattr(
        send_domain.mail_tasks,
        "task_send_transient",
        SimpleNamespace(apply_async=apply_async_fn),
    )


def test_V2_172_BB_01():
    mail = _make_mail(adding=False)
    with pytest.raises(RuntimeError, match="persisted mail"):
        send_domain.send_transient(mail)


def test_V2_172_BB_02(monkeypatch):
    _stub_deps(monkeypatch, lambda **kw: None)
    mail = _make_mail(adding=True, to="")
    with pytest.raises(ValueError, match="empty mail.to"):
        send_domain.send_transient(mail)


def test_V2_172_BB_03(monkeypatch):
    calls = []
    _stub_deps(monkeypatch, lambda **kw: calls.append(kw))
    mail = _make_mail(event=SimpleNamespace(pk=7))
    assert send_domain.send_transient(mail, force_global_backend=False) is None
    assert len(calls) == 1
    assert calls[0]["kwargs"]["event_id"] == 7
    assert calls[0]["ignore_result"] is True
    assert mail.sent is not None
    assert mail.state == QueuedMailStates.SENT


def test_V2_172_BB_04(monkeypatch):
    calls = []
    _stub_deps(monkeypatch, lambda **kw: calls.append(kw))
    mail = _make_mail(event=SimpleNamespace(pk=7))
    assert send_domain.send_transient(mail, force_global_backend=True) is None
    assert calls[0]["kwargs"]["event_id"] is None
    assert mail.sent is not None
    assert mail.state == QueuedMailStates.SENT


def test_V2_172_BB_05(monkeypatch):
    calls = []
    _stub_deps(monkeypatch, lambda **kw: calls.append(kw))
    mail = _make_mail(event=None)
    assert send_domain.send_transient(mail) is None
    assert calls[0]["kwargs"]["event_id"] is None
    assert mail.sent is not None
    assert mail.state == QueuedMailStates.SENT


def test_V2_172_BB_06(monkeypatch):
    logged = []

    def fail(**kw):
        raise OperationalError("broker down")

    _stub_deps(monkeypatch, fail)
    monkeypatch.setattr(send_domain.logger, "exception", lambda *a: logged.append(a))
    mail = _make_mail(event=SimpleNamespace(pk=7))
    assert send_domain.send_transient(mail) is None
    assert len(logged) == 1
    assert mail.sent is None
    assert mail.state == QueuedMailStates.DRAFT
