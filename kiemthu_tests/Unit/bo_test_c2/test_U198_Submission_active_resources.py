# U198 (Submission.active_resources) — Bộ test Hộp trắng (C2)
from datetime import timedelta
from types import SimpleNamespace
import pytest
from django.core.exceptions import ObjectDoesNotExist
from django.utils.timezone import now
from pretalx.submission.enums import SubmissionStates
from pretalx.submission.models.submission import Submission


pytestmark = pytest.mark.unit

def _make_submission_for_editable(
    *,
    has_event=True,
    state=SubmissionStates.DRAFT,
    type_deadline=None,
    cfp_deadline=None,
    access_code=None,
    track_requires_code=False,
    has_track=True,
    type_requires_code=False,
    speakers_can_edit=True,
    active_review_phase=None,
):
    if not has_event:
        class _NoEvent:
            @property
            def event(self):
                raise ObjectDoesNotExist

        return _NoEvent()

    event = SimpleNamespace(
        cfp=SimpleNamespace(deadline=cfp_deadline),
        get_feature_flag=lambda name: speakers_can_edit
        if name == "speakers_can_edit_submissions"
        else False,
        active_review_phase=active_review_phase,
    )
    track = (
        SimpleNamespace(requires_access_code=track_requires_code) if has_track else None
    )
    submission_type = SimpleNamespace(
        deadline=type_deadline,
        requires_access_code=type_requires_code,
    )
    return SimpleNamespace(
        event=event,
        state=state,
        submission_type=submission_type,
        track=track,
        access_code=access_code,
    )


def test_submission_active_resources_filters_and_sorts():
    r_link_b = SimpleNamespace(link="https://b.example", resource=None)
    r_link_a = SimpleNamespace(link="https://a.example", resource=None)
    r_file = SimpleNamespace(link="", resource=SimpleNamespace(name="slides.pdf"))
    r_none_file = SimpleNamespace(link="", resource=SimpleNamespace(name="None"))
    r_empty = SimpleNamespace(link="", resource=None)
    sub = SimpleNamespace(
        resources=SimpleNamespace(
            all=lambda: [r_link_b, r_none_file, r_file, r_empty, r_link_a]
        )
    )

    result = Submission.active_resources.func(sub)

    assert result == [r_file, r_link_a, r_link_b]
