from types import SimpleNamespace

import pytest
from django import forms

from pretalx.mail.interfaces.forms import queued_mail as queued_mail_module
from pretalx.mail.interfaces.forms.queued_mail import MailDetailForm

pytestmark = pytest.mark.unit


class _DummySpeakersM2M:
    def __init__(self):
        self.added = []

    def add(self, speaker):
        self.added.append(speaker)


def _make_mail_detail_form(monkeypatch, *, changed_data, to_value, speaker_map):
    form = object.__new__(MailDetailForm)
    form._changed_data = changed_data
    form.has_changed = lambda: bool(changed_data)
    form.changed_data = changed_data
    form.instance = SimpleNamespace(text_html="<p>cached</p>")

    saved_calls = []
    obj = SimpleNamespace(
        event=SimpleNamespace(slug="conf"),
        to=to_value,
        to_speakers=_DummySpeakersM2M(),
        save=lambda: saved_calls.append("obj.save"),
    )

    monkeypatch.setattr(forms.ModelForm, "save", lambda self, *a, **kw: obj)
    monkeypatch.setattr(
        queued_mail_module,
        "speaker_by_email",
        lambda event, address: speaker_map.get(address),
    )
    return form, obj, saved_calls


def test_mail_detail_form_save_unchanged_keeps_html_and_skips_speaker_lookup(
    monkeypatch,
):
    form, obj, saved_calls = _make_mail_detail_form(
        monkeypatch,
        changed_data=[],
        to_value="a@example.com",
        speaker_map={},
    )

    result = form.save()

    assert result is obj
    assert form.instance.text_html == "<p>cached</p>"
    assert obj.to_speakers.added == []
    assert saved_calls == []


def test_mail_detail_form_save_clears_text_html_and_resolves_some_speakers(
    monkeypatch,
):
    alice = SimpleNamespace(email="alice@example.com")
    form, obj, saved_calls = _make_mail_detail_form(
        monkeypatch,
        changed_data=["text", "to"],
        to_value=" Alice@example.com , , unknown@example.com ",
        speaker_map={"alice@example.com": alice},
    )

    result = form.save()

    assert result is obj
    assert form.instance.text_html is None
    assert obj.to_speakers.added == [alice]
    assert obj.to == "unknown@example.com"
    assert saved_calls == ["obj.save"]


def test_mail_detail_form_save_empties_to_when_all_addresses_match_or_blank(
    monkeypatch,
):
    alice = SimpleNamespace(email="alice@example.com")
    form, obj, saved_calls = _make_mail_detail_form(
        monkeypatch,
        changed_data=["to"],
        to_value="alice@example.com",
        speaker_map={"alice@example.com": alice},
    )

    form.save()

    assert obj.to_speakers.added == [alice]
    assert obj.to == ""
    assert saved_calls == ["obj.save"]


def test_mail_detail_form_save_handles_none_to_when_to_changed(monkeypatch):
    form, obj, saved_calls = _make_mail_detail_form(
        monkeypatch,
        changed_data=["to"],
        to_value=None,
        speaker_map={},
    )

    form.save()

    assert obj.to == ""
    assert saved_calls == ["obj.save"]
