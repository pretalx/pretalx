# U350 (BaseEventExtraLinkFormSet.save_new) — Bộ test Hộp trắng (C2)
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
