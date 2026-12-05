# U178 (InfoForm.clean_additional_speaker) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('emails, max_speakers', [([], None), (['a@x.org'], 3)], ids=['U178-BB-01', 'U178-BB-02'])
def test_additional_speaker_new_valid(ev, emails, max_speakers):
    assert clean_speakers(ev, emails, max_speakers) == emails


def test_U178_BB_03(ev):
    sub = draft(ev, invitations=["A@x.org"])
    assert clean_speakers(ev, ["a@x.org"], 2, instance=sub) == ["a@x.org"]


def test_U178_BB_04(ev):
    sub = draft(ev)
    assert clean_speakers(ev, ["new@x.org"], 3, instance=sub) == ["new@x.org"]


def test_U178_BB_05(ev):
    sub = draft(ev, invitations=["inv@x.org"])
    with pytest.raises(
        forms.ValidationError,
        match=r"Currently: 1 speaker\(s\) and 1 pending invitation\(s\)\.",
    ):
        clean_speakers(ev, ["new@x.org"], 2, instance=sub)
