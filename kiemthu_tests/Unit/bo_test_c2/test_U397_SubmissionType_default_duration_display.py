# U397 (SubmissionType.default_duration_display) — Bộ test Hộp trắng (C2)
import pytest
from pretalx.submission.models.type import SubmissionType, humanize_duration


pytestmark = pytest.mark.unit


def test_submission_type_default_duration_display_empty_when_zero():
    sub_type = SubmissionType(default_duration=0)

    assert sub_type.default_duration_display == ""


def test_submission_type_default_duration_display_formats_duration():
    sub_type = SubmissionType(default_duration=30)

    result = sub_type.default_duration_display

    assert result.endswith(humanize_duration(30))
    assert ":" in result
