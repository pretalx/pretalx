# U196 (SubmissionInfoForm._configure_submission_types) — Bộ test Hộp trắng (C2)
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


def test_submission_info_form_configure_submission_types_branches(monkeypatch):
    monkeypatch.setattr(
        submission_forms_module,
        "available_submission_types_for_submitter",
        lambda event, access_code, instance: (_DummyQuery(["t1", "t2"]), False),
    )

    form = object.__new__(SubmissionInfoForm)
    form.event = SimpleNamespace(cfp=SimpleNamespace(require_duration=True))
    form.access_code = None
    form.instance = SimpleNamespace(access_code=None)
    form.fields = {
        "submission_type": SimpleNamespace(
            widget=SimpleNamespace(description_field="desc"),
            queryset=None,
            disabled=False,
        ),
        "duration": SimpleNamespace(required=False, help_text="Duration."),
    }
    form._submission_type_locked = lambda: True

    form._configure_submission_types()
    assert form.fields["submission_type"].widget.description_field is None
    assert form.fields["submission_type"].disabled is True

    bound_calls = []
    form.event = SimpleNamespace(cfp=SimpleNamespace(require_duration=False))
    form._submission_type_locked = lambda: False
    form._bind_choice_field = lambda field, qs, restricted: bound_calls.append(
        (field, restricted)
    )
    form._configure_submission_types()
    assert bound_calls == [("submission_type", False)]
    assert str(phrases.base.duration_help) in form.fields["duration"].help_text

    form.fields["duration"].required = True
    form.fields["duration"].help_text = "Duration."
    form._configure_submission_types()
    assert form.fields["duration"].help_text == "Duration."
