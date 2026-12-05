from types import SimpleNamespace

import pytest
from django import forms
from django.forms.models import BaseInlineFormSet

from pretalx.event.interfaces.forms import event as event_forms
from pretalx.event.models.event import Event

pytestmark = pytest.mark.unit


class _DummyRelQuery:
    def __init__(self, pks=()):
        self._pks = list(pks)

    def all(self):
        return self

    def filter(self, **kwargs):
        return self

    def values_list(self, *args, **kwargs):
        return list(self._pks)


def _make_event_instance(
    *,
    show_featured="always",
    custom_domain="",
    use_tracks=True,
    plugin_locales=(),
    submission_type_pks=(1,),
    track_pks=(2,),
):
    ev = Event(
        slug="conf",
        name="Conf",
        locales="en",
        content_locales="en",
        custom_domain=custom_domain,
        feature_flags={
            "show_featured": show_featured,
            "use_tracks": use_tracks,
        },
    )
    ev.urls = SimpleNamespace(featured="/conf/featured/")
    ev.plugin_locales = list(plugin_locales)
    ev.available_content_locales = [("en", "English")]
    ev._sub_types_qs = _DummyRelQuery(submission_type_pks)
    ev._tracks_qs = _DummyRelQuery(track_pks)
    return ev


def test_event_form_init_with_fonts_tracks_custom_domain_and_non_admin(monkeypatch):
    monkeypatch.setattr(
        event_forms,
        "get_fonts",
        lambda instance: {"Roboto": {}, "Open Sans": {}},
    )
    monkeypatch.setattr(Event, "submission_types", property(lambda self: self._sub_types_qs))
    monkeypatch.setattr(Event, "tracks", property(lambda self: self._tracks_qs))

    instance = _make_event_instance(
        show_featured="always",
        custom_domain="https://conf.example.com",
        use_tracks=True,
        plugin_locales=["en"],
        submission_type_pks=[10],
        track_pks=[20],
    )

    form = event_forms.EventForm(instance=instance, is_administrator=False)

    assert "featured_sessions_text" in form.fields
    assert form.fields["slug"].widget.addon_before == "https://conf.example.com/"
    assert form.fields["slug"].disabled is True
    assert "heading_font" in form.fields
    assert "text_font" in form.fields
    assert form.initial["attendee_signup_types"] == [10]
    assert form.initial["attendee_signup_tracks"] == [20]


def test_event_form_init_without_fonts_tracks_featured_and_as_admin(monkeypatch):
    monkeypatch.setattr(event_forms, "get_fonts", lambda instance: {})
    monkeypatch.setattr(Event, "submission_types", property(lambda self: self._sub_types_qs))
    monkeypatch.setattr(Event, "tracks", property(lambda self: self._tracks_qs))

    instance = _make_event_instance(
        show_featured="never",
        custom_domain="",
        use_tracks=False,
    )

    form = event_forms.EventForm(instance=instance, is_administrator=True)

    assert "featured_sessions_text" not in form.fields
    assert form.fields["slug"].disabled is False
    assert "heading_font" not in form.fields
    assert "text_font" not in form.fields
    assert "attendee_signup_tracks" not in form.fields


def test_base_event_extra_link_formset_save_new_sets_role_and_respects_commit(monkeypatch):
    saved_instances = []

    def fake_save_new(self, form, commit=True):
        inst = SimpleNamespace(
            role=None,
            save=lambda: saved_instances.append(inst),
        )
        return inst

    monkeypatch.setattr(BaseInlineFormSet, "save_new", fake_save_new)

    formset = event_forms.BaseEventExtraLinkFormSet.__new__(
        event_forms.BaseEventExtraLinkFormSet
    )
    formset.role = "footer"

    inst_committed = formset.save_new(form=SimpleNamespace(), commit=True)
    inst_uncommitted = formset.save_new(form=SimpleNamespace(), commit=False)

    assert inst_committed.role == "footer"
    assert inst_uncommitted.role == "footer"
    assert saved_instances == [inst_committed]


def test_event_wizard_organiser_form_submitted_organiser():
    form = event_forms.EventWizardOrganiserForm.__new__(
        event_forms.EventWizardOrganiserForm
    )
    form.prefix = None
    form.is_bound = False
    form.data = {}
    form.fields = {"organiser": SimpleNamespace(clean=lambda v: v)}
    assert form.submitted_organiser is None

    form.is_bound = True
    form.data = {"organiser": "org-1"}
    form.fields = {"organiser": SimpleNamespace(clean=lambda v: f"cleaned:{v}")}
    assert form.submitted_organiser == "cleaned:org-1"

    def raise_validation(v):
        raise forms.ValidationError("invalid")

    form.fields = {"organiser": SimpleNamespace(clean=raise_validation)}
    assert form.submitted_organiser is None


def test_event_wizard_plugin_form_init_handles_empty_and_copied_plugins(monkeypatch):
    monkeypatch.setattr(event_forms, "get_all_plugins_grouped", lambda: {})
    empty_form = event_forms.EventWizardPluginForm()
    assert "plugins" not in empty_form.fields

    plugins = [
        SimpleNamespace(module="plugin.one", name="One"),
        SimpleNamespace(module="plugin.two", name="Two"),
    ]
    monkeypatch.setattr(
        event_forms,
        "get_all_plugins_grouped",
        lambda: {("cat", "Category"): plugins},
    )

    plain_form = event_forms.EventWizardPluginForm()
    assert plain_form.fields["plugins"].initial == []

    copied_form = event_forms.EventWizardPluginForm(
        copy_from_event=SimpleNamespace(plugin_list=["plugin.two", "plugin.missing"])
    )
    assert copied_form.fields["plugins"].initial == ["plugin.two"]
