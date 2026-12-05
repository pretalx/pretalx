# U067 (SubmissionOrgaForm._configure_attendee_signup_required) — Bộ test Hộp trắng (C2)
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


def test_submission_orga_form_configure_attendee_signup_required_branches():
    form = object.__new__(SubmissionOrgaForm)
    form.initial = {}

    form.event = SimpleNamespace(get_feature_flag=lambda name: False)
    form.fields = {"attendee_signup_required": SimpleNamespace(choices=[])}
    form._configure_attendee_signup_required()
    assert "attendee_signup_required" not in form.fields

    form.event = SimpleNamespace(get_feature_flag=lambda name: True)
    form.fields = {}
    form._configure_attendee_signup_required()

    for adding, req_val, track_req, type_req, expected in (
        (False, True, True, False, "true"),
        (False, False, False, True, "false"),
        (False, None, False, False, "unknown"),
        (True, True, False, False, "unknown"),
    ):
        field = SimpleNamespace(choices=[])
        form.fields = {"attendee_signup_required": field}
        form.initial = {}
        form.instance = SimpleNamespace(
            _state=SimpleNamespace(adding=adding),
            attendee_signup_required=req_val,
            track_id=1 if track_req else None,
            track=SimpleNamespace(attendee_signup_required=track_req),
            submission_type_id=1 if type_req else None,
            submission_type=SimpleNamespace(attendee_signup_required=type_req),
        )
        form._configure_attendee_signup_required()
        assert form.initial["attendee_signup_required"] == expected
        assert len(field.choices) == 3
