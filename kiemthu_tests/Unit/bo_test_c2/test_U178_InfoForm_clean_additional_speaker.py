# U178 (InfoForm.clean_additional_speaker) — Bộ test Hộp trắng (C2)
from datetime import datetime
from types import SimpleNamespace
import pytest
from django import forms
from pretalx.common.text.phrases import phrases
from pretalx.submission.enums import SubmissionStates
from pretalx.submission.interfaces.forms import submission as submission_forms_module
from pretalx.submission.interfaces.forms.submission import (
    InfoForm,
    SubmissionInfoForm,
    SubmissionOrgaForm,
)
from pretalx.submission.models.submission import Submission


pytestmark = pytest.mark.unit

class _DummyQuery:
    def __init__(self, items=()):
        self._items = list(items)

    def all(self):
        return self

    def first(self):
        return self._items[0] if self._items else None

    def exists(self):
        return bool(self._items)

    def filter(self, *args, **kwargs):
        return self

    def select_related(self, *args, **kwargs):
        return self

    def order_by(self, *args, **kwargs):
        return self

    def visible(self):
        return self

    def values_list(self, *args, **kwargs):
        return self._items

    def count(self):
        return len(self._items)

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items)

def _make_orga_event(
    *,
    tags=(),
    submission_types=("t1", "t2"),
    tracks=("tr1",),
    has_active_tracks=True,
    content_locales=("en", "de"),
    present_multiple_times=True,
    attendee_signup=True,
):
    return SimpleNamespace(
        cfp=SimpleNamespace(
            settings={"count_length_in": "chars"},
            fields={},
            tag_limits=(None, None),
        ),
        submission_types=_DummyQuery(submission_types),
        tags=_DummyQuery(tags),
        rooms=SimpleNamespace(visible=lambda: _DummyQuery(["r1"])),
        tracks=_DummyQuery(tracks),
        has_active_tracks=has_active_tracks,
        content_locales=list(content_locales),
        named_content_locales=[(loc, loc) for loc in content_locales],
        get_feature_flag=lambda name: {
            "present_multiple_times": present_multiple_times,
            "attendee_signup": attendee_signup,
        }.get(name, False),
    )


def test_info_form_clean_additional_speaker_branches(monkeypatch):
    limit_calls = []
    monkeypatch.setattr(
        submission_forms_module,
        "validate_speakers_within_limit",
        lambda event, *, current, pending, additional: limit_calls.append(
            (current, pending, additional)
        ),
    )

    form = object.__new__(InfoForm)
    form.event = SimpleNamespace()

    form.cleaned_data = {"additional_speaker": []}
    assert form.clean_additional_speaker() == []
    assert limit_calls == []

    form.instance = SimpleNamespace(_state=SimpleNamespace(adding=True))
    form.cleaned_data = {"additional_speaker": ["a@example.com", "b@example.com"]}
    assert form.clean_additional_speaker() == ["a@example.com", "b@example.com"]
    assert limit_calls == [(1, 0, 2)]

    limit_calls.clear()
    form.instance = SimpleNamespace(
        _state=SimpleNamespace(adding=False),
        invitations=_DummyQuery(["A@example.com"]),
        speakers=_DummyQuery(["s1", "s2"]),
    )
    form.cleaned_data = {"additional_speaker": ["a@example.com"]}
    assert form.clean_additional_speaker() == ["a@example.com"]
    assert limit_calls == []

    form.cleaned_data = {"additional_speaker": ["a@example.com", "c@example.com"]}
    assert form.clean_additional_speaker() == ["a@example.com", "c@example.com"]
    assert limit_calls == [(2, 1, 1)]
