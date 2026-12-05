"""V2-006 (WriteSessionMailForm.clean) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: cleaned_data['submissions'], cleaned_data['speakers'], event.current_schedule, has_filters, tổ hợp người nhận, managed_recipients, Input [self] → speaker.effective_email (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U013 (WriteSessionMailForm.clean) — Bộ test Phân hoạch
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


def test_U013_BB_01(ev):
    s1, s2 = speaker(ev, email="s1@x.org"), speaker(ev, email="s2@x.org")
    a = submission(ev, [s1, s2])
    form = make_form(ev, filtered_submissions=ev.submissions.filter(pk=a.pk), has_filters=True)
    assert form.is_valid(), form.errors
    assert form._recipients == [
        {"submission": a, "speaker": s1},
        {"submission": a, "speaker": s2},
    ]
    assert form.unreachable_recipients == []


def test_U013_BB_02(ev):
    s3 = SpeakerFactory(event=ev, user=UserFactory(email=""), email="")
    b = submission(ev, [s3], code="ABC")
    sched = schedule(ev)
    x = TalkSlotFactory(submission=b, schedule=sched, is_visible=True)
    s4 = speaker(ev, user=False, email="s4@x.org")
    form = make_form(
        ev, {"submissions": ["ABC"], "speakers": [s4.pk], "managed_recipients": "exclude"}
    )
    assert form.is_valid(), form.errors
    assert form._recipients == [{"submission": b, "slot": x, "speaker": s3}]
    assert form.unreachable_recipients == [s3]


def test_U013_BB_03(ev):
    s7 = speaker(ev, user=False, email="s7@x.org")
    a = submission(ev, [s7])
    sched = schedule(ev)
    TalkSlotFactory(submission=a, schedule=sched, is_visible=False)
    s1 = speaker(ev, email="s1@x.org")
    s5 = speaker(ev, user=False, email="s5@x.org")
    form = make_form(
        ev,
        {"speakers": [s1.pk, s5.pk], "managed_recipients": "only"},
        filtered_submissions=ev.submissions.filter(pk=a.pk),
        has_filters=True,
    )
    assert form.is_valid(), form.errors
    assert form._recipients == [{"submission": a, "speaker": s7}, {"speaker": s5}]
    assert form.unreachable_recipients == []


def test_U013_BB_04(ev):
    form = make_form(ev, {"submissions": [], "speakers": []})
    assert not form.is_valid()
    assert (
        "Please select at least one filter or specific proposals/speakers as recipients."
        in form.non_field_errors()
    )
