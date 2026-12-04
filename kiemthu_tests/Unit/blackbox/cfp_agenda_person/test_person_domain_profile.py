import pytest
from freezegun import freeze_time

from pretalx.person.domain import profile as profile_domain
from pretalx.person.domain.profile import create_speaker_profile, merge_speaker_profiles
from pretalx.person.enums import SpeakerProfileOrigin
from pretalx.person.models import SpeakerProfile
from pretalx.submission.models import Answer, SpeakerRole
from tests.factories import (
    AnswerFactory,
    AvailabilityFactory,
    EventFactory,
    FeedbackFactory,
    ProfilePictureFactory,
    QueuedMailFactory,
    QuestionFactory,
    SpeakerFactory,
    SpeakerRoleFactory,
    SubmissionFactory,
    UserFactory,
)


def _log(obj, action):
    return obj.logged_actions().get(action_type=action)


@pytest.mark.django_db
def test_U191_BB_01():
    event, orga = EventFactory(), UserFactory()
    profile = create_speaker_profile(
        event, name="Ann", email="a@x.org", locale="de", log_user=orga
    )
    profile = SpeakerProfile.objects.get(pk=profile.pk)
    assert (profile.event_id, profile.name, profile.email, profile.locale) == (
        event.pk, "Ann", "a@x.org", "de",
    )
    assert profile.origin == SpeakerProfileOrigin.ORGA
    assert profile.user_id is None
    log = _log(profile, "pretalx.speaker.create")
    assert log.is_orga_action is True
    assert log.person == orga
    assert log.data == {"email": "a@x.org", "name": "Ann"}


@pytest.mark.django_db
@pytest.mark.parametrize(
    "kwargs, expected",
    [
        ({"email": "b@x.org", "name": "", "locale": ""}, (None, "b@x.org", None)),
        ({"name": "Bob", "email": "", "locale": "de"}, ("Bob", None, "de")),
    ],
    ids=["U191-BB-02", "U191-BB-03"],
)
def test_create_speaker_profile_partial(kwargs, expected):
    profile = create_speaker_profile(EventFactory(), **kwargs)
    profile.refresh_from_db()
    assert (profile.name, profile.email, profile.locale) == expected


@pytest.mark.django_db
def test_U191_BB_04():
    event = EventFactory()
    with pytest.raises(ValueError, match=r"create_speaker_profile\(\) requires an email or a name"):
        create_speaker_profile(event, name="", email=None)
    assert not SpeakerProfile.objects.filter(event=event).exists()


def _speaker_q(event):
    return QuestionFactory(event=event, target="speaker")


def _answer(question, speaker):
    return AnswerFactory(question=question, speaker=speaker, submission=None)


@pytest.mark.django_db
def test_U019_BB_01(mocker):
    with freeze_time("2026-01-01"):
        event = EventFactory()
        s1 = SubmissionFactory(event=event)
        merged = SpeakerFactory(event=event, user=None, name="M", internal_notes="m", has_arrived=True)
        survivor = SpeakerFactory(event=event, name="S", internal_notes="s", has_arrived=False)
        pm, ps = ProfilePictureFactory(user=None), ProfilePictureFactory(user=survivor.user)
        merged.profile_picture, survivor.profile_picture = pm, ps
        merged.save(), survivor.save()
        m_av = [AvailabilityFactory(event=event, person=merged) for _ in range(2)]
        s_av = AvailabilityFactory(event=event, person=survivor)
        q1 = _speaker_q(event)
        s_ans, m_ans = _answer(q1, survivor), _answer(q1, merged)
        SpeakerRoleFactory(submission=s1, speaker=survivor)
        m_role = SpeakerRoleFactory(submission=s1, speaker=merged)
        ps_updated = ps.updated
    spy = mocker.spy(profile_domain, "adopt_profile_picture")
    choices = {"name": "merged", "picture": "merged", "availability": "merged", f"question_{q1.pk}": "merged"}
    with freeze_time("2026-01-02"):
        merge_speaker_profiles(merged, survivor, choices=choices)
    survivor.refresh_from_db()
    ps.refresh_from_db()
    assert survivor.name == "M"
    assert survivor.internal_notes == "s\n\nm"
    assert survivor.has_arrived is True
    assert survivor.profile_picture_id == pm.pk
    assert merged.profile_picture is None
    assert ps.updated > ps_updated
    spy.assert_called_once()
    assert set(survivor.availabilities.all().values_list("pk", flat=True)) == {a.pk for a in m_av}
    assert not Answer.objects.filter(pk=s_ans.pk).exists()
    assert Answer.objects.get(pk=m_ans.pk).speaker_id == survivor.pk
    assert not SpeakerRole.objects.filter(pk=m_role.pk).exists()
    assert not SpeakerProfile.objects.filter(pk=merged.pk).exists()
    assert s_av.pk not in survivor.availabilities.values_list("pk", flat=True)
    data = _log(survivor, "pretalx.speaker.merge").data
    assert data["merged_code"] == merged.code
    assert data["choices"] == choices
    assert data["internal_notes_merged"] is True
    assert data["has_arrived_merged"] is True


@pytest.mark.django_db
def test_U019_BB_02():
    with freeze_time("2026-01-01"):
        event = EventFactory()
        s2 = SubmissionFactory(event=event)
        merged = SpeakerFactory(event=event, user=None, name="M", internal_notes="m", has_arrived=False)
        survivor = SpeakerFactory(event=event, name="S", internal_notes="", has_arrived=False)
        pm, ps = ProfilePictureFactory(user=None), ProfilePictureFactory(user=survivor.user)
        merged.profile_picture, survivor.profile_picture = pm, ps
        merged.save(), survivor.save()
        for _ in range(2):
            AvailabilityFactory(event=event, person=merged)
        s_av = AvailabilityFactory(event=event, person=survivor)
        q2 = _speaker_q(event)
        m_ans = _answer(q2, merged)
        role = SpeakerRoleFactory(submission=s2, speaker=merged)
        feedback = FeedbackFactory(talk=s2, speaker=merged)
        mail = QueuedMailFactory(event=event)
        mail.to_speakers.add(merged)
        pm_updated = pm.updated
    with freeze_time("2026-01-02"):
        merge_speaker_profiles(merged, survivor, choices={})
    survivor.refresh_from_db()
    pm.refresh_from_db()
    assert survivor.name == "S"
    assert survivor.internal_notes == "m"
    assert survivor.has_arrived is False
    assert "has_arrived_merged" not in _log(survivor, "pretalx.speaker.merge").data
    assert survivor.profile_picture_id == ps.pk
    assert pm.updated > pm_updated
    assert list(survivor.availabilities.values_list("pk", flat=True)) == [s_av.pk]
    assert Answer.objects.get(pk=m_ans.pk).speaker_id == survivor.pk
    role.refresh_from_db()
    assert role.speaker_id == survivor.pk
    feedback.refresh_from_db()
    assert feedback.speaker_id == survivor.pk
    assert list(mail.to_speakers.all()) == [survivor]


@pytest.mark.django_db
def test_U019_BB_03():
    event = EventFactory()
    merged = SpeakerFactory(event=event, user=None, name="M", internal_notes="")
    survivor = SpeakerFactory(event=event, internal_notes="s")
    q1 = _speaker_q(event)
    s_ans, m_ans = _answer(q1, survivor), _answer(q1, merged)
    merge_speaker_profiles(merged, survivor, choices={})
    survivor.refresh_from_db()
    assert survivor.internal_notes == "s"
    assert "internal_notes_merged" not in _log(survivor, "pretalx.speaker.merge").data
    assert not Answer.objects.filter(pk=m_ans.pk).exists()
    assert list(survivor.answers.values_list("pk", flat=True)) == [s_ans.pk]


@pytest.mark.django_db
def test_U019_BB_04():
    event = EventFactory()
    merged = SpeakerFactory(event=event, user=None, name="M")
    survivor = SpeakerFactory(event=event)
    q3 = _speaker_q(event)
    m_ans = _answer(q3, merged)
    merge_speaker_profiles(merged, survivor, choices={f"question_{q3.pk}": "survivor"})
    assert not Answer.objects.filter(pk=m_ans.pk).exists()
    assert not survivor.answers.filter(question=q3).exists()
