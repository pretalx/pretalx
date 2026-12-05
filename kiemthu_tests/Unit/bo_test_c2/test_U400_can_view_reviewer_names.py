# U400 (can_view_reviewer_names) — Bộ test Hộp trắng (C2)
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
        (SimpleNamespace(can_see_reviewer_names=True), True),
        (SimpleNamespace(can_see_reviewer_names=False), False),
    ),
)
def test_can_view_reviewer_names_branches(phase, expected):
    obj = SimpleNamespace(event=SimpleNamespace(active_review_phase=phase))

    assert can_view_reviewer_names(None, obj) is expected
