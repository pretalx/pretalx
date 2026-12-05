# U197 (SubmissionOrgaForm.clean) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('start, end, with_room', [(None, None, False), ((10, 0, 0), (10, 30, 0), True), ((10, 0, 0), None, True)], ids=['U197-BB-01', 'U197-BB-02', 'U197-BB-03'])
def test_orga_clean_ok(ev, start, end, with_room):
    room = RoomFactory(event=ev) if with_room else None
    errors = run_orga_clean(
        ev,
        start=at(ev, *start) if start else None,
        end=at(ev, *end) if end else None,
        room=room,
    )
    assert not errors


def test_U197_BB_04(ev):
    errors = run_orga_clean(ev, room=RoomFactory(event=ev))
    assert errors["room"] == [
        "You cannot assign a room without setting the start time as well."
    ]


def test_U197_BB_05(ev):
    errors = run_orga_clean(ev, start=at(ev, 10))
    assert errors["start"] == [
        "You cannot set a start time without assigning the room as well."
    ]


@pytest.mark.parametrize('end', [(9, 0, 0)], ids=['U197-BB-06'])
def test_orga_clean_end_before_start(ev, end):
    errors = run_orga_clean(
        ev, start=at(ev, 10), end=at(ev, *end), room=RoomFactory(event=ev)
    )
    assert errors["end"] == ["The end time has to be after the start time."]
