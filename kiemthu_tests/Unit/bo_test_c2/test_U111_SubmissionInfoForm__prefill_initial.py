# U111 (SubmissionInfoForm._prefill_initial) — Bộ test Hộp trắng (C2)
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
