# U399 (can_be_removed) — Bộ test Hộp trắng (C2)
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
    ("obj", "expected"),
    (
        (None, None),
        (SimpleNamespace(state=SubmissionStates.SUBMITTED), True),
        (SimpleNamespace(state=SubmissionStates.DRAFT), False),
    ),
)
def test_can_be_removed_branches(obj, expected):
    assert can_be_removed(None, obj) is expected
