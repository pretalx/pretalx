from types import SimpleNamespace

import pytest

from pretalx.person import rules
from pretalx.person.models import SpeakerProfile

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("user", "expected"),
    (
        (None, False),
        (SimpleNamespace(is_anonymous=True), False),
        (
            SimpleNamespace(
                is_anonymous=False,
                get_permissions_for_event=lambda event: {"is_reviewer"},
            ),
            True,
        ),
        (
            SimpleNamespace(
                is_anonymous=False,
                get_permissions_for_event=lambda event: {
                    "is_reviewer",
                    "can_change_submissions",
                },
            ),
            False,
        ),
        (
            SimpleNamespace(
                is_anonymous=False,
                get_permissions_for_event=lambda event: {"can_change_event_settings"},
            ),
            False,
        ),
    ),
)
def test_is_only_reviewer_branches(user, expected):
    obj = SimpleNamespace(event=SimpleNamespace(pk=1))

    assert rules.is_only_reviewer(user, obj) is expected


def test_is_deletable_speaker_profile_rejects_non_speaker_profile():
    assert rules.is_deletable_speaker_profile(None, SimpleNamespace()) is False


def test_is_deletable_speaker_profile_rejects_unmanaged_profile():
    profile = SpeakerProfile(user_id=5)

    assert rules.is_deletable_speaker_profile(None, profile) is False


@pytest.mark.parametrize(
    ("submission_count", "expected"),
    (
        (0, True),
        (2, False),
    ),
)
def test_is_deletable_speaker_profile_uses_annotated_submission_count(
    submission_count, expected
):
    profile = SpeakerProfile.__new__(SpeakerProfile)
    profile.user_id = None
    profile.submission_count = submission_count

    assert rules.is_deletable_speaker_profile(None, profile) is expected


@pytest.mark.parametrize(
    ("has_submissions", "expected"),
    (
        (False, True),
        (True, False),
    ),
)
def test_is_deletable_speaker_profile_falls_back_to_submissions_exists(
    monkeypatch, has_submissions, expected
):
    profile = SpeakerProfile.__new__(SpeakerProfile)
    profile.user_id = None
    monkeypatch.setattr(
        SpeakerProfile,
        "submissions",
        SimpleNamespace(exists=lambda: has_submissions),
    )

    assert rules.is_deletable_speaker_profile(None, profile) is expected
