# U249 (MailDetail.form_valid) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import MailDetail


pytestmark = pytest.mark.unit

def _make_mail_detail(monkeypatch, action, send_errors=None):
    recorded = {"error": [], "success": [], "send_draft": [], "super": []}
    event = SimpleNamespace(
        orga_urls=SimpleNamespace(outbox="/orga/event/mails/outbox/")
    )
    view = MailDetail()
    view.request = RequestFactory().post("/orga/event/mails/1/")
    view.request.event = event
    view.object = SimpleNamespace(event=event)

    base_with_form_valid = next(
        cls for cls in MailDetail.__mro__[1:] if "form_valid" in cls.__dict__
    )
    monkeypatch.setattr(
        base_with_form_valid,
        "form_valid",
        lambda self, form: recorded["super"].append(form) or "super-response",
    )
    monkeypatch.setattr(
        mails_views,
        "get_send_mail_exceptions",
        lambda req: send_errors or [],
    )
    monkeypatch.setattr(
        mails_views,
        "send_draft",
        lambda instance: recorded["send_draft"].append(instance),
    )
    monkeypatch.setattr(
        mails_views.messages,
        "error",
        lambda req, msg: recorded["error"].append(str(msg)),
    )
    monkeypatch.setattr(
        mails_views.messages,
        "success",
        lambda req, msg: recorded["success"].append(str(msg)),
    )

    form = SimpleNamespace(
        instance=SimpleNamespace(event=None),
        data={"form": action},
    )
    return view, form, event, recorded


def test_mail_detail_form_valid_save_action(monkeypatch):
    view, form, event, recorded = _make_mail_detail(monkeypatch, "save")

    result = view.form_valid(form)

    assert result == "super-response"
    assert form.instance.event is event
    assert recorded["send_draft"] == []
    assert len(recorded["success"]) == 1
    assert "saved" in recorded["success"][0]


def test_mail_detail_form_valid_send_action_with_errors(monkeypatch):
    view, form, event, recorded = _make_mail_detail(
        monkeypatch, "send", send_errors=["Err 1", "Err 2"]
    )

    result = view.form_valid(form)

    assert result.status_code == 302
    assert result.url == "/orga/event/mails/outbox/"
    assert recorded["error"] == ["Err 1", "Err 2"]
    assert recorded["send_draft"] == []
    assert recorded["success"] == []


def test_mail_detail_form_valid_send_action_success(monkeypatch):
    view, form, event, recorded = _make_mail_detail(
        monkeypatch, "send", send_errors=[]
    )

    result = view.form_valid(form)

    assert result == "super-response"
    assert recorded["send_draft"] == [form.instance]
    assert len(recorded["success"]) == 1
    assert "sent" in recorded["success"][0]
    assert recorded["error"] == []
