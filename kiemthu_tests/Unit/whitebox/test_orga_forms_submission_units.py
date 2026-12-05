from contextlib import nullcontext
from types import SimpleNamespace

import pytest
from django import forms

from pretalx.orga.forms import submission as submission_forms
from pretalx.person.models import SpeakerProfile

pytestmark = pytest.mark.unit


def test_remove_speaker_form_init_keeps_or_pops_delete_profile():
    form_without_delete = submission_forms.RemoveSpeakerForm(can_delete_profile=False)
    form_with_delete = submission_forms.RemoveSpeakerForm(can_delete_profile=True)

    assert "delete_profile" not in form_without_delete.fields
    assert "delete_profile" in form_with_delete.fields


def _make_event(*, named_locales=None, locale="en"):
    return SimpleNamespace(
        orga_urls=SimpleNamespace(speaker_search="/orga/speakers/search"),
        named_locales=named_locales if named_locales is not None else [("en", "English")],
        locale=locale,
    )


def test_add_speaker_form_init_non_standalone_single_locale_uses_cached_variant(
    monkeypatch,
):
    event = _make_event(named_locales=[("en", "English")], locale="en")
    template = SimpleNamespace(subject="Subj", text="Text")
    monkeypatch.setattr(
        submission_forms, "mail_template_by_role", lambda ev, role: template
    )
    monkeypatch.setattr(
        submission_forms.AddSpeakerForm,
        "invite_template_variants",
        property(lambda self: {"en": {"subject": "Cached Subj", "text": "Cached Text"}}),
    )

    form = submission_forms.AddSpeakerForm(event=event, standalone=False)

    assert form.created_profile is False
    assert form.invite_role == submission_forms.MailTemplateRoles.NEW_SPEAKER_INVITE
    assert "locale" not in form.fields
    assert form.fields["invite_subject"].initial == "Cached Subj"
    assert form.fields["invite_text"].initial == "Cached Text"


def test_add_speaker_form_init_standalone_multi_locale_renders_missing_variant(
    monkeypatch,
):
    event = _make_event(
        named_locales=[("en", "English"), ("de", "German")],
        locale="de",
    )
    template = SimpleNamespace(subject="Subj", text="Text")
    monkeypatch.setattr(
        submission_forms, "mail_template_by_role", lambda ev, role: template
    )
    monkeypatch.setattr(
        submission_forms.AddSpeakerForm,
        "invite_template_variants",
        property(lambda self: {}),
    )
    monkeypatch.setattr(
        submission_forms.AddSpeakerForm,
        "_render_invite",
        lambda self, loc: {"subject": f"S:{loc}", "text": f"T:{loc}"},
    )

    form = submission_forms.AddSpeakerForm(event=event, standalone=True)

    assert form.invite_role == submission_forms.MailTemplateRoles.STANDALONE_SPEAKER_INVITE
    assert form.fields["speaker"].widget.attrs["data-existing-selectable"] == "false"
    assert form.fields["send_invite"].initial is True
    assert form.fields["locale"].choices == [("en", "English"), ("de", "German")]
    assert form.fields["locale"].initial == "de"
    assert form.fields["invite_subject"].initial == "S:de"
    assert form.fields["invite_text"].initial == "T:de"


def test_add_speaker_form_init_bound_skips_invite_initial(monkeypatch):
    event = _make_event(named_locales=[], locale="en")
    monkeypatch.setattr(
        submission_forms,
        "mail_template_by_role",
        lambda ev, role: SimpleNamespace(),
    )

    form = submission_forms.AddSpeakerForm(data={}, event=event)

    assert "locale" not in form.fields
    assert form.fields["invite_subject"].initial is None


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


def test_add_speaker_form_resolve_speaker_returns_selected_profile():
    form = object.__new__(submission_forms.AddSpeakerForm)
    profile = SpeakerProfile()
    form.cleaned_data = {"speaker": profile}

    assert form._resolve_speaker(user=None) is profile


def test_add_speaker_form_resolve_speaker_returns_existing_by_email(monkeypatch):
    form = object.__new__(submission_forms.AddSpeakerForm)
    form.event = SimpleNamespace(slug="conf")
    form.cleaned_data = {"speaker": None, "email": "ada@example.com"}
    existing = SimpleNamespace(email="ada@example.com")
    monkeypatch.setattr(
        submission_forms,
        "speaker_by_email",
        lambda event, email: existing if email == "ada@example.com" else None,
    )

    assert form._resolve_speaker(user=None) is existing


def test_add_speaker_form_resolve_speaker_creates_new_profile(monkeypatch):
    form = object.__new__(submission_forms.AddSpeakerForm)
    form.event = SimpleNamespace(slug="conf")
    form.created_profile = False
    form.cleaned_data = {
        "speaker": None,
        "email": "new@example.com",
        "name": "New Speaker",
        "locale": "",
    }
    user = SimpleNamespace(pk=5)
    created = SimpleNamespace(pk=10)
    monkeypatch.setattr(submission_forms, "speaker_by_email", lambda ev, em: None)
    captured = {}

    def fake_create(event, **kwargs):
        captured["event"] = event
        captured["kwargs"] = kwargs
        return created

    monkeypatch.setattr(submission_forms, "create_speaker_profile", fake_create)

    result = form._resolve_speaker(user=user)

    assert result is created
    assert form.created_profile is True
    assert captured["event"] is form.event
    assert captured["kwargs"] == {
        "name": "New Speaker",
        "email": "new@example.com",
        "locale": None,
        "log_user": user,
    }
