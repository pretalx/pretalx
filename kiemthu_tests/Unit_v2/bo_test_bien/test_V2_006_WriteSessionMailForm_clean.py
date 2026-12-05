"""V2-006 (WriteSessionMailForm.clean) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: cleaned_data['submissions'], cleaned_data['speakers'], event.current_schedule (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U013 (WriteSessionMailForm.clean) — Bộ test Biên & Cận biên


import pytest


from pretalx.mail.interfaces.forms.compose import WriteSessionMailForm


from pretalx.person.enums import SpeakerProfileOrigin


from tests.factories import (
    EventFactory,
    ScheduleFactory,
    SpeakerFactory,
    SubmissionFactory,
    TalkSlotFactory,
    UserFactory,
)


from tests.factories import EventFactory, OrganiserFactory, UserFactory


@pytest.fixture
def organiser(db):
    return OrganiserFactory()


@pytest.fixture
def event(organiser):
    return EventFactory(organiser=organiser, name="Conf")


@pytest.fixture
def user(db):
    return UserFactory()


pytestmark = pytest.mark.django_db


@pytest.fixture
def ev():
    return EventFactory()


def speaker(event, user=True, email=None):
    """Bare (orga-origin) speaker so that it is selectable in the form."""
    return SpeakerFactory(
        event=event,
        user=UserFactory() if user else None,
        email=email,
        origin=SpeakerProfileOrigin.ORGA,
    )


def submission(event, speakers, **kwargs):
    sub = SubmissionFactory(event=event, **kwargs)
    for pos, spk in enumerate(speakers):
        sub.speakers.add(spk, through_defaults={"position": pos})
    return sub


def schedule(event):
    return ScheduleFactory(event=event, version="v1")


def make_form(event, data=None, **kwargs):
    payload = {"subject_0": "Hi", "text_0": "Body", **(data or {})}
    return WriteSessionMailForm(data=payload, event=event, **kwargs)


def test_U013_BB_05(ev):
    s3 = speaker(ev, email="s3@x.org")
    b = submission(ev, [s3], code="ABC")
    form = make_form(ev, {"submissions": ["ABC"]})
    assert form.is_valid(), form.errors
    assert form._recipients == [{"submission": b, "speaker": s3}]


def test_U013_BB_06(ev):
    s4 = speaker(ev, user=False, email="s4@x.org")
    form = make_form(ev, {"speakers": [s4.pk]})
    assert form.is_valid(), form.errors
    assert form._recipients == [{"speaker": s4}]


def test_U013_BB_07(ev):
    s1 = speaker(ev, email="s1@x.org")
    a = submission(ev, [s1])
    x = TalkSlotFactory(submission=a, schedule=schedule(ev), is_visible=True)
    form = make_form(ev, filtered_submissions=ev.submissions.filter(pk=a.pk), has_filters=True)
    assert form.is_valid(), form.errors
    assert form._recipients == [{"submission": a, "slot": x, "speaker": s1}]


def test_U013_BB_08(ev):
    s1 = speaker(ev, email="s1@x.org")
    a = submission(ev, [s1])
    sched = schedule(ev)
    x = TalkSlotFactory(submission=a, schedule=sched, is_visible=True)
    y = TalkSlotFactory(submission=a, schedule=sched, is_visible=True)
    form = make_form(ev, filtered_submissions=ev.submissions.filter(pk=a.pk), has_filters=True)
    assert form.is_valid(), form.errors
    got = [(e["submission"], e["slot"], e["speaker"]) for e in form._recipients]
    assert len(got) == 2 and set(got) == {(a, x, s1), (a, y, s1)}
