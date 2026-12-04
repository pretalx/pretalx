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


def test_submission_editable_without_event_is_true():
    sub = _make_submission_for_editable(has_event=False)

    assert Submission.editable.func(sub) is True


@pytest.mark.parametrize(
    (
        "deadline_delta",
        "access_code",
        "track_requires_code",
        "type_requires_code",
        "expected",
    ),
    (
        (timedelta(days=1), None, False, False, True),
        (timedelta(days=-1), None, False, False, False),
        (timedelta(days=-1), SimpleNamespace(time_valid=True), True, False, True),
        (timedelta(days=1), SimpleNamespace(time_valid=False), True, False, False),
        (timedelta(days=1), None, False, True, False),
    ),
)
def test_submission_editable_draft_branches(
    deadline_delta,
    access_code,
    track_requires_code,
    type_requires_code,
    expected,
):
    sub = _make_submission_for_editable(
        state=SubmissionStates.DRAFT,
        cfp_deadline=now() + deadline_delta,
        access_code=access_code,
        track_requires_code=track_requires_code,
        type_requires_code=type_requires_code,
    )

    assert bool(Submission.editable.func(sub)) is expected


@pytest.mark.parametrize(
    (
        "state",
        "speakers_can_edit",
        "deadline_delta",
        "active_review_phase",
        "expected",
    ),
    (
        (SubmissionStates.SUBMITTED, False, timedelta(days=1), None, False),
        (SubmissionStates.SUBMITTED, True, timedelta(days=1), None, True),
        (SubmissionStates.SUBMITTED, True, timedelta(days=-1), None, False),
        (
            SubmissionStates.SUBMITTED,
            True,
            timedelta(days=-1),
            SimpleNamespace(speakers_can_change_submissions=True),
            True,
        ),
        (
            SubmissionStates.SUBMITTED,
            True,
            timedelta(days=-1),
            SimpleNamespace(speakers_can_change_submissions=False),
            False,
        ),
        (SubmissionStates.ACCEPTED, True, timedelta(days=-1), None, True),
        (SubmissionStates.REJECTED, True, timedelta(days=1), None, False),
    ),
)
def test_submission_editable_non_draft_branches(
    state, speakers_can_edit, deadline_delta, active_review_phase, expected
):
    sub = _make_submission_for_editable(
        state=state,
        speakers_can_edit=speakers_can_edit,
        cfp_deadline=now() + deadline_delta,
        active_review_phase=active_review_phase,
    )

    assert bool(Submission.editable.func(sub)) is expected


def test_submission_integer_uuid_encodes_code_and_empty():
    empty_sub = SimpleNamespace(code_charset=Submission.code_charset, code="")
    sample_code = Submission.code_charset[0] + "0"
    coded_sub = SimpleNamespace(code_charset=Submission.code_charset, code=sample_code)
    base = len(Submission.code_charset) + 6

    assert Submission.integer_uuid.func(empty_sub) == 0
    assert Submission.integer_uuid.func(coded_sub) == base - 1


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
