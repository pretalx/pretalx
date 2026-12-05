# U309 (Submission.integer_uuid) — Bộ test Hộp trắng (C2)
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


def test_submission_integer_uuid_encodes_code_and_empty():
    empty_sub = SimpleNamespace(code_charset=Submission.code_charset, code="")
    sample_code = Submission.code_charset[0] + "0"
    coded_sub = SimpleNamespace(code_charset=Submission.code_charset, code=sample_code)
    base = len(Submission.code_charset) + 6

    assert Submission.integer_uuid.func(empty_sub) == 0
    assert Submission.integer_uuid.func(coded_sub) == base - 1
