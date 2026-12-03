from types import SimpleNamespace

import pytest

from pretalx.submission.enums import SubmissionStates
from pretalx.submission.rules import (
    can_be_removed,
    can_view_reviewer_names,
    reviewer_can_create_tags,
)

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("phase", "expected"),
    (
        (None, False),
        (SimpleNamespace(can_tag_submissions="create_tags"), True),
        (SimpleNamespace(can_tag_submissions="use_tags"), False),
    ),
)
def test_reviewer_can_create_tags_branches(phase, expected):
    obj = SimpleNamespace(event=SimpleNamespace(active_review_phase=phase))

    assert reviewer_can_create_tags(None, obj) is expected


@pytest.mark.parametrize(
    ("obj", "expected"),
    (
        (None, None),
        (SimpleNamespace(state=SubmissionStates.SUBMITTED), True),
        (SimpleNamespace(state=SubmissionStates.DRAFT), False),
    ),
)
def test_can_be_removed_branches(obj, expected):
    assert can_be_removed(None, obj) is expected


@pytest.mark.parametrize(
    ("phase", "expected"),
    (
        (None, False),
        (SimpleNamespace(can_see_reviewer_names=True), True),
        (SimpleNamespace(can_see_reviewer_names=False), False),
    ),
)
def test_can_view_reviewer_names_branches(phase, expected):
    obj = SimpleNamespace(event=SimpleNamespace(active_review_phase=phase))

    assert can_view_reviewer_names(None, obj) is expected
