# U398 (reviewer_can_create_tags) — Bộ test Hộp trắng (C2)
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
