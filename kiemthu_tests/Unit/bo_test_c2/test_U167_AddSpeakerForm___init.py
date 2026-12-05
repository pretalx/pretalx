# U167 (AddSpeakerForm.__init__) — Bộ test Hộp trắng (C2)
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
