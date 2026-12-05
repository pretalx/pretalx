# U111 (SubmissionInfoForm._prefill_initial) — Bộ test Phân hoạch
import datetime as dt
from types import SimpleNamespace
import pytest
from django import forms
from django.forms.utils import ErrorDict
from django.utils import timezone
from pretalx.common.text.phrases import phrases
from pretalx.submission.interfaces.forms.submission import (
    InfoForm,
    SubmissionInfoForm,
    SubmissionOrgaForm,
)
from pretalx.submission.models import Submission
from tests.factories import (
    EventFactory,
    RoomFactory,
    SpeakerRoleFactory,
    SubmissionFactory,
    SubmissionInvitationFactory,
    SubmissionTypeFactory,
    SubmitterAccessCodeFactory,
    TagFactory,
    TalkSlotFactory,
    TrackFactory,
)
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


DURATION_HELP = " " + str(phrases.base.duration_help)

BASE_DURATION_HELP = str(Submission._meta.get_field("duration").help_text)

@pytest.fixture
def ev(db):
    return EventFactory()

def set_cfp_field(event, key, **conf):
    event.cfp.fields[key] = conf
    event.cfp.save()

def at(event, hour, minute=0, second=0):
    return dt.datetime.combine(
        event.date_from, dt.time(hour, minute, second), tzinfo=event.tz
    )

def prefill(event, initial, instance=None, access_code=None):
    fake = SimpleNamespace(event=event, access_code=access_code)
    SubmissionInfoForm._prefill_initial(fake, initial, instance=instance)
    return initial

def clean_speakers(event, emails, max_speakers=None, instance=None):
    set_cfp_field(event, "additional_speaker", visibility="optional", max=max_speakers)
    form = InfoForm(event, instance=instance)
    form.cleaned_data = {"additional_speaker": emails}
    return form.clean_additional_speaker()

def draft(event, invitations=()):
    sub = SubmissionFactory(event=event, state="draft")
    SpeakerRoleFactory(submission=sub)
    for email in invitations:
        SubmissionInvitationFactory(submission=sub, email=email)
    return sub

@pytest.fixture
def signup_ev(ev):
    ev.feature_flags["attendee_signup"] = True
    ev.save()
    return ev

def run_orga_clean(event, start=None, end=None, room=None):
    form = SubmissionOrgaForm(event)
    form.cleaned_data = {"start": start, "end": end, "room": room}
    form._errors = ErrorDict()
    form.clean()
    return form._errors


def test_U111_BB_01(ev):
    result = prefill(ev, {})
    assert result == {"submission_type": ev.cfp.default_type, "content_locale": "en"}


def test_U111_BB_02(ev):
    st3, st5 = SubmissionTypeFactory(event=ev), SubmissionTypeFactory(event=ev)
    t1 = TrackFactory(event=ev)
    ac = SubmitterAccessCodeFactory(event=ev)
    ac.submission_types.add(st3)
    ac.tracks.add(t1)
    result = prefill(ev, {"submission_type": st5}, access_code=ac)
    assert result["submission_type"] == st3
    assert result["track"] == t1
    assert result["content_locale"] == ev.locale


def test_U111_BB_03(ev):
    st1 = SubmissionTypeFactory(event=ev)
    inst = Submission(event=ev, submission_type=st1, content_locale="de")
    assert prefill(ev, {}, instance=inst) == {}


@pytest.mark.xfail(
    reason="NGHI LỖI: instance chưa có submission_type -> truy cập FK không null "
    "ném RelatedObjectDoesNotExist thay vì lấy type từ access code",
    raises=Submission.submission_type.RelatedObjectDoesNotExist,
    strict=True,
)
def test_U111_BB_04(ev):
    st3 = SubmissionTypeFactory(event=ev)
    ac = SubmitterAccessCodeFactory(event=ev)
    ac.submission_types.add(st3)
    inst = Submission(event=ev, content_locale="")
    result = prefill(ev, {}, instance=inst, access_code=ac)
    assert result["submission_type"] == st3
    assert result["content_locale"] == ev.locale
    assert "track" not in result


def test_U111_BB_05(ev):
    ac = SubmitterAccessCodeFactory(event=ev)
    result = prefill(ev, {}, access_code=ac)
    assert result["submission_type"] == ev.cfp.default_type
    assert result["track"] is None
