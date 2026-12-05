# U282 (EventWizardOrganiserForm.submitted_organiser) — Bộ test Hộp trắng (C2)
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
