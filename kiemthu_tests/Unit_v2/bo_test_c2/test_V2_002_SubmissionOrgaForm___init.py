# U003 (SubmissionOrgaForm.__init__) — Bộ test Hộp trắng (C2)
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
