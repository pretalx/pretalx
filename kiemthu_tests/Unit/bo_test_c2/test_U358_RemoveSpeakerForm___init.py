# U358 (RemoveSpeakerForm.__init__) — Bộ test Hộp trắng (C2)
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


def test_remove_speaker_form_init_keeps_or_pops_delete_profile():
    form_without_delete = submission_forms.RemoveSpeakerForm(can_delete_profile=False)
    form_with_delete = submission_forms.RemoveSpeakerForm(can_delete_profile=True)

    assert "delete_profile" not in form_without_delete.fields
    assert "delete_profile" in form_with_delete.fields
