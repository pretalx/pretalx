# V2-097 (AccessCodeSendForm.__init__) — Bộ test Hộp trắng (C2)
from datetime import datetime
from types import SimpleNamespace

import pytest
from django import forms

from pretalx.submission.interfaces.forms import access_code as ac_module
from pretalx.submission.interfaces.forms.access_code import AccessCodeSendForm

pytestmark = pytest.mark.unit


@pytest.fixture
def form_stubs(monkeypatch):
    captured = {}

    def fake_super_init(self, *args, **kwargs):
        captured["kwargs"] = kwargs

    monkeypatch.setattr(forms.Form, "__init__", fake_super_init)
    monkeypatch.setattr(
        ac_module,
        "get_mail_context",
        lambda event, inviting_user, safe_extra_context: {
            "url": safe_extra_context["url"],
            "inviting_speaker": inviting_user.name,
        },
    )
    monkeypatch.setattr(ac_module, "truncate_subject", lambda s: s)
    monkeypatch.setattr(ac_module, "format_map", lambda tpl, ctx: tpl.format(**ctx))
    return captured


def _make_inst(*, tracks=(), types=(), valid_until=None):
    return SimpleNamespace(
        event=SimpleNamespace(name="EventX"),
        tracks=SimpleNamespace(all=lambda: [SimpleNamespace(name=t) for t in tracks]),
        submission_types=SimpleNamespace(all=lambda: [SimpleNamespace(name=s) for s in types]),
        valid_until=valid_until,
        urls=SimpleNamespace(cfp_url="https://example.com/x"),
    )


def test_c2_L70_false_L79_false_L87_true_L91_false(form_stubs):
    """Phủ nhánh L70->L78 (Sai), L79->L87 (Sai), L87->L88 (Đúng), L91->L100 (Sai)."""
    AccessCodeSendForm(instance=_make_inst(), user=SimpleNamespace(name="Admin"))
    text = form_stubs["kwargs"]["initial"]["text"]
    assert "It will allow you to submit a proposal to our CfP." in text
    assert "valid until" not in text


def test_c2_L70_true_L79_true_L87_false_L91_true(form_stubs):
    """Phủ nhánh L70->L71 (Đúng), L79->L80 (Đúng), L87->L91 (Sai), L91->L92 (Đúng)."""
    AccessCodeSendForm(
        instance=_make_inst(
            tracks=["Core"],
            types=["Keynote"],
            valid_until=datetime(2026, 8, 1, 9, 0, 0),
        ),
        user=SimpleNamespace(name="Admin"),
    )
    text = form_stubs["kwargs"]["initial"]["text"]
    assert "track(s): Core." in text
    assert "session type(s): Keynote." in text
    assert "This access code is valid until 2026-08-01 09:00." in text
    assert "It will allow you to submit a proposal to our CfP." not in text
