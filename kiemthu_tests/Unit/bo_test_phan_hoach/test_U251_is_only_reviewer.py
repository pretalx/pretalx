# U251 (is_only_reviewer) — Bộ test Phân hoạch
import pytest
from django.contrib.auth.models import AnonymousUser
from django.db.models import Count
from pretalx.person.models import SpeakerProfile
from pretalx.person.rules import is_deletable_speaker_profile, is_only_reviewer
from tests.factories import (
    EventFactory,
    SpeakerFactory,
    SpeakerRoleFactory,
    SubmissionFactory,
    TeamFactory,
    UserFactory,
)


def _team(event, user, **perms):
    team = TeamFactory(organiser=event.organiser, all_events=True, **perms)
    team.members.add(user)
    return team

def _managed_profile(event, with_submission=False):
    profile = SpeakerFactory(event=event, user=None, name="Managed")
    if with_submission:
        SpeakerRoleFactory(submission=SubmissionFactory(event=event), speaker=profile)
    return profile


@pytest.mark.django_db
@pytest.mark.parametrize(
    "teams, expected",
    [
        ([{"is_reviewer": True, "can_change_submissions": False}], True),
        (
            [
                {"is_reviewer": True, "can_change_submissions": False},
                {"can_change_submissions": True},
            ],
            False,
        ),
        ([], False),
    ],
    ids=["U251-BB-01", "U251-BB-02", "U251-BB-03"],
)
def test_is_only_reviewer_logged_in(teams, expected):
    submission = SubmissionFactory()
    user = UserFactory()
    for perms in teams:
        _team(submission.event, user, **perms)
    assert is_only_reviewer(user, submission) is expected


@pytest.mark.django_db
@pytest.mark.parametrize(
    "user", [None, AnonymousUser()], ids=["U251-BB-04", "U251-BB-05"]
)
def test_is_only_reviewer_no_user(user):
    assert is_only_reviewer(user, SubmissionFactory()) is False
