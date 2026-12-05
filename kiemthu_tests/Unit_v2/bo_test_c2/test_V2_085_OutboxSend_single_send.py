from types import SimpleNamespace

from pretalx.mail.enums import QueuedMailStates
from pretalx.mail.models import QueuedMail
from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import OutboxSend


def _setup(monkeypatch, mail=None, missing=False, errors=(), headers=None):
    err_msgs = []
    ok_msgs = []
    sent = []

    monkeypatch.setattr(mails_views.messages, "error", lambda req, msg: err_msgs.append(str(msg)))
    monkeypatch.setattr(mails_views.messages, "success", lambda req, msg: ok_msgs.append(str(msg)))
    monkeypatch.setattr(mails_views, "get_send_mail_exceptions", lambda req: list(errors))
    monkeypatch.setattr(
        mails_views, "send_draft", lambda m, requestor=None: sent.append(m)
    )

    def fake_get(pk=None):
        if missing:
            raise QueuedMail.DoesNotExist()
        return mail

    event = SimpleNamespace(
        queued_mails=SimpleNamespace(get=fake_get),
        orga_urls=SimpleNamespace(outbox="/outbox/"),
    )
    request = SimpleNamespace(event=event, user="U", headers=headers or {})
    view = SimpleNamespace(request=request, kwargs={"pk": 1})
    return view, request, err_msgs, ok_msgs, sent


def test_V2_085_C2_branch_does_not_exist(monkeypatch):
    # Nhánh except QueuedMail.DoesNotExist (L167→L174)
    view, request, err_msgs, _, sent = _setup(monkeypatch, missing=True)
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert len(err_msgs) == 1
    assert sent == []


def test_V2_085_C2_branch_not_draft(monkeypatch):
    # Nhánh L175→L176 (Đúng)
    view, request, err_msgs, _, sent = _setup(
        monkeypatch, mail=SimpleNamespace(state=QueuedMailStates.SENT)
    )
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert len(err_msgs) == 1
    assert sent == []


def test_V2_085_C2_branch_errors_loop(monkeypatch):
    # Nhánh L175→L178 (Sai), L179→L180 (Đúng), L180→L181 (lặp), L180→L182 (thoát vòng lặp)
    view, request, err_msgs, _, sent = _setup(
        monkeypatch,
        mail=SimpleNamespace(state=QueuedMailStates.DRAFT),
        errors=["E1", "E2"],
    )
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert err_msgs == ["E1", "E2"]
    assert sent == []


def test_V2_085_C2_branch_hx_request_true(monkeypatch):
    # Nhánh L179→L183 (Sai), L184→L185 (Đúng)
    view, request, _, ok_msgs, sent = _setup(
        monkeypatch,
        mail=SimpleNamespace(state=QueuedMailStates.DRAFT),
        errors=[],
        headers={"HX-Request": "true"},
    )
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 200
    assert resp["HX-Trigger"] == "updateSidebarCount"
    assert len(sent) == 1
    assert ok_msgs == []


def test_V2_085_C2_branch_hx_request_false(monkeypatch):
    # Nhánh L179→L183 (Sai), L184→L188 (Sai)
    view, request, _, ok_msgs, sent = _setup(
        monkeypatch,
        mail=SimpleNamespace(state=QueuedMailStates.DRAFT),
        errors=[],
        headers={},
    )
    resp = OutboxSend.single_send(view, request)
    assert resp.status_code == 302
    assert len(sent) == 1
    assert len(ok_msgs) == 1
