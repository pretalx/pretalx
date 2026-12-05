# U252 (is_deletable_speaker_profile) — Bộ test Phân hoạch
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
def test_U252_BB_01():
    profile = _managed_profile(EventFactory())
    assert is_deletable_speaker_profile(UserFactory(), profile) is True


@pytest.mark.django_db
@pytest.mark.parametrize('count, expected', [(3, False)], ids=['U252-BB-02'])
def test_is_deletable_annotated(count, expected):
    profile = _managed_profile(EventFactory())
    profile.submission_count = count
    assert is_deletable_speaker_profile(UserFactory(), profile) is expected


@pytest.mark.django_db
def test_U252_BB_03():
    assert is_deletable_speaker_profile(UserFactory(), UserFactory()) is False


@pytest.mark.django_db
def test_U252_BB_04():
    profile = SpeakerFactory()
    assert is_deletable_speaker_profile(UserFactory(), profile) is False
