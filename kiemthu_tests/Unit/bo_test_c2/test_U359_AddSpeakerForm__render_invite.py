# U359 (AddSpeakerForm._render_invite) — Bộ test Hộp trắng (C2)
from contextlib import nullcontext
from types import SimpleNamespace
import pytest
from django import forms
from pretalx.orga.forms import submission as submission_forms
from pretalx.person.models import SpeakerProfile


pytestmark = pytest.mark.unit

def _make_event(*, named_locales=None, locale="en"):
    return SimpleNamespace(
        orga_urls=SimpleNamespace(speaker_search="/orga/speakers/search"),
        named_locales=named_locales if named_locales is not None else [("en", "English")],
        locale=locale,
    )


@pytest.mark.parametrize("with_submission", (False, True))
def test_add_speaker_form_render_invite_passes_optional_submission(
    monkeypatch, with_submission
):
    form = object.__new__(submission_forms.AddSpeakerForm)
    form.event = SimpleNamespace(slug="conf")
    form.submission = SimpleNamespace(code="ABC") if with_submission else None
    form.invite_template = SimpleNamespace(subject="Hi {name}", text="Body {name}")
    captured = {}

    monkeypatch.setattr(submission_forms, "override", lambda loc: nullcontext())

    def fake_get_mail_context(**kwargs):
        captured["kwargs"] = kwargs
        return {"name": "Ada"}

    monkeypatch.setattr(submission_forms, "get_mail_context", fake_get_mail_context)
    monkeypatch.setattr(
        submission_forms,
        "format_map",
        lambda tpl, ctx, raise_on_missing=False: tpl.format(**ctx),
    )

    rendered = form._render_invite("en")

    assert rendered == {"subject": "Hi Ada", "text": "Body Ada"}
    assert ("submission" in captured["kwargs"]) is with_submission
