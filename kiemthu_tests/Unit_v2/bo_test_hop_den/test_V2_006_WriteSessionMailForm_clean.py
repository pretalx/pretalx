"""V2-006 (WriteSessionMailForm.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): cleaned_data['submissions'], cleaned_data['speakers'], event.current_schedule
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): has_filters, tổ hợp người nhận, managed_recipients, Input [self] → speaker.effective_email
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
