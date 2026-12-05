# U141 (EventWizardPluginForm.__init__) — Bộ test Hộp trắng (C2)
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
