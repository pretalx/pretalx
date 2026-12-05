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


def test_submission_info_form_prefill_initial_branches():
    form = object.__new__(SubmissionInfoForm)
    form.access_code = SimpleNamespace(
        submission_types=_DummyQuery(["code-type"]),
        tracks=_DummyQuery(["code-track"]),
    )
    form.event = SimpleNamespace(
        cfp=SimpleNamespace(default_type="default-type"),
        locale="de",
    )

    initial_new = {}
    form._prefill_initial(initial_new, instance=None)
    assert initial_new == {
        "submission_type": "code-type",
        "track": "code-track",
        "content_locale": "de",
    }

    form.access_code = None
    initial_existing = {"submission_type": "initial-type"}
    existing = SimpleNamespace(submission_type=None, content_locale="")
    form._prefill_initial(initial_existing, instance=existing)
    assert initial_existing == {
        "submission_type": "initial-type",
        "content_locale": "de",
    }

    initial_filled = {"submission_type": "keep", "content_locale": "fr"}
    filled_instance = SimpleNamespace(submission_type="inst-type", content_locale="en")
    form._prefill_initial(initial_filled, instance=filled_instance)
    assert initial_filled == {"submission_type": "keep", "content_locale": "fr"}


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


def test_submission_orga_form_init_new_and_existing_branches(monkeypatch):
    monkeypatch.setattr(
        SubmissionOrgaForm,
        "_configure_attendee_signup_required",
        lambda self: None,
    )

    event = _make_orga_event(tags=["tag1"], content_locales=("en", "de"))
    new_instance = Submission(state=SubmissionStates.SUBMITTED)
    form_new = SubmissionOrgaForm(event=event, instance=new_instance)

    assert "state" in form_new.fields
    assert all(
        choice[0] != SubmissionStates.DRAFT for choice in form_new.fields["state"].choices
    )
    assert form_new.fields["state"].initial == SubmissionStates.SUBMITTED
    assert "room" in form_new.fields
    assert form_new.fields["abstract"].widget.attrs["rows"] == 2
    assert form_new.fields["tags"].required is False
    assert str(phrases.base.duration_help) in form_new.fields["duration"].help_text
    assert form_new.fields["content_locale"].choices == [("en", "en"), ("de", "de")]

    slot = SimpleNamespace(
        room="room-1",
        local_start=datetime(2026, 5, 1, 10, 0),
        local_end=datetime(2026, 5, 1, 11, 0),
    )
    existing = SimpleNamespace(
        _state=SimpleNamespace(adding=False),
        state=SubmissionStates.REJECTED,
        slots=_DummyQuery([slot]),
        anonymised={"title": "Anon Title"},
        tags=_DummyQuery(["tag-a"]),
        pk=1,
    )
    monkeypatch.setattr(
        forms.ModelForm,
        "__init__",
        lambda self, *args, **kwargs: setattr(
            self,
            "fields",
            {
                "submission_type": SimpleNamespace(
                    queryset=_DummyQuery(["t1"]),
                    widget=SimpleNamespace(is_required=False, attrs={}),
                ),
                "tags": SimpleNamespace(
                    queryset=None,
                    required=True,
                    help_text="",
                    widget=SimpleNamespace(is_required=False, attrs={}),
                ),
                "state": SimpleNamespace(
                    choices=[],
                    initial=None,
                    widget=SimpleNamespace(is_required=False, attrs={}),
                ),
                "slot_count": SimpleNamespace(
                    widget=SimpleNamespace(is_required=False, attrs={}),
                ),
                "track": SimpleNamespace(
                    queryset=None,
                    widget=SimpleNamespace(is_required=False, attrs={}),
                ),
                "content_locale": SimpleNamespace(
                    choices=[],
                    widget=SimpleNamespace(is_required=False, attrs={}),
                ),
                "duration": SimpleNamespace(
                    required=True,
                    help_text="",
                    widget=SimpleNamespace(is_required=False, attrs={}),
                ),
            },
        )
        or setattr(self, "instance", kwargs.get("instance") or existing),
    )

    event_minimal = _make_orga_event(
        tags=(),
        submission_types=("t1",),
        has_active_tracks=False,
        content_locales=("en",),
        present_multiple_times=False,
    )
    form_anon = SubmissionOrgaForm(
        event=event_minimal, anonymise=True, instance=existing
    )
    assert "state" not in form_anon.fields
    assert "tags" not in form_anon.fields
    assert "slot_count" not in form_anon.fields
    assert "track" not in form_anon.fields
    assert "content_locale" not in form_anon.fields
    assert "room" not in form_anon.fields

    existing_no_slot = SimpleNamespace(
        _state=SimpleNamespace(adding=False),
        state=SubmissionStates.ACCEPTED,
        slots=_DummyQuery([]),
    )
    form_no_slot = SubmissionOrgaForm(
        event=event_minimal, anonymise=False, instance=existing_no_slot
    )
    assert "room" in form_no_slot.fields

    monkeypatch.setattr(
        forms.ModelForm,
        "__init__",
        lambda self, *args, **kwargs: setattr(self, "fields", {})
        or setattr(self, "instance", kwargs.get("instance") or existing_no_slot),
    )
    form_empty_fields = SubmissionOrgaForm(
        event=event, anonymise=False, instance=existing_no_slot
    )
    assert "room" in form_empty_fields.fields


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


def test_submission_orga_form_clean_branches(monkeypatch):
    def fake_validate_range(*, start, end):
        if start and end and end < start:
            raise forms.ValidationError("end before start")

    monkeypatch.setattr(
        submission_forms_module, "validate_slot_time_range", fake_validate_range
    )

    form = object.__new__(SubmissionOrgaForm)
    form.read_only = False
    errors = []
    form.add_error = lambda field, exc: errors.append((field, str(exc)))

    monkeypatch.setattr(
        forms.ModelForm,
        "clean",
        lambda self: {
            "start": datetime(2026, 5, 1, 12, 0),
            "end": datetime(2026, 5, 1, 10, 0),
            "room": None,
        },
    )
    form.clean()
    assert [field for field, _ in errors] == ["end", "start"]

    errors.clear()
    monkeypatch.setattr(
        forms.ModelForm,
        "clean",
        lambda self: {"start": None, "end": None, "room": "Room A"},
    )
    form.clean()
    assert [field for field, _ in errors] == ["room"]

    errors.clear()
    monkeypatch.setattr(
        forms.ModelForm,
        "clean",
        lambda self: {
            "start": datetime(2026, 5, 1, 10, 0),
            "end": datetime(2026, 5, 1, 11, 0),
            "room": "Room A",
        },
    )
    result = form.clean()
    assert errors == []
    assert result["room"] == "Room A"
