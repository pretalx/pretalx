# U199 (Submission.requires_signup) — Bộ test Hộp trắng (C2)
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


@pytest.mark.parametrize(
    (
        "annotated",
        "attendee_signup_required",
        "track_id",
        "track_requires",
        "submission_type_id",
        "type_requires",
        "expected",
    ),
    (
        (True, False, None, False, None, False, True),
        (None, False, 1, True, 1, True, False),
        (None, None, 1, True, None, False, True),
        (None, None, None, False, None, False, False),
        (None, None, 1, False, 2, True, True),
        (None, None, 1, False, 2, False, False),
    ),
)
def test_submission_requires_signup_branches(
    annotated,
    attendee_signup_required,
    track_id,
    track_requires,
    submission_type_id,
    type_requires,
    expected,
):
    sub = SimpleNamespace(
        _annotated_requires_signup=annotated,
        attendee_signup_required=attendee_signup_required,
        track_id=track_id,
        track=SimpleNamespace(attendee_signup_required=track_requires)
        if track_id
        else None,
        submission_type_id=submission_type_id,
        submission_type=SimpleNamespace(attendee_signup_required=type_requires)
        if submission_type_id
        else None,
    )

    assert Submission.requires_signup.func(sub) is expected
