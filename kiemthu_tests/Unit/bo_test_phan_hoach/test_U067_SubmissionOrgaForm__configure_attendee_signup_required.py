# U067 (SubmissionOrgaForm._configure_attendee_signup_required) — Bộ test Phân hoạch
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


def test_U067_BB_01(signup_ev):
    track = TrackFactory(event=signup_ev, attendee_signup_required=True)
    inst = SubmissionFactory(
        event=signup_ev, track=track, attendee_signup_required=True
    )
    form = SubmissionOrgaForm(signup_ev, instance=inst)
    field = form.fields["attendee_signup_required"]
    assert field.choices[0] == ("unknown", "Default (currently: Requires signup)")
    assert form.initial["attendee_signup_required"] == "true"


@pytest.mark.parametrize(
    "value, expected_initial",
    [(False, "false"), (None, "unknown")],
    ids=["U067-BB-02", "U067-BB-03"],
)
def test_signup_no_inherited(signup_ev, value, expected_initial):
    track = TrackFactory(event=signup_ev, attendee_signup_required=False)
    st = SubmissionTypeFactory(event=signup_ev, attendee_signup_required=False)
    inst = SubmissionFactory(
        event=signup_ev, track=track, submission_type=st,
        attendee_signup_required=value,
    )
    form = SubmissionOrgaForm(signup_ev, instance=inst)
    choices = form.fields["attendee_signup_required"].choices
    assert choices[0] == ("unknown", "Default (currently: No signup)")
    assert {"true", "false"} <= {c[0] for c in choices}
    assert form.initial["attendee_signup_required"] == expected_initial


def test_U067_BB_04(signup_ev):
    st = SubmissionTypeFactory(event=signup_ev, attendee_signup_required=True)
    form = SubmissionOrgaForm(
        signup_ev, instance=Submission(event=signup_ev, submission_type=st)
    )
    choices = form.fields["attendee_signup_required"].choices
    assert choices[0] == ("unknown", "Default (currently: Requires signup)")
    assert form.initial["attendee_signup_required"] == "unknown"


def test_U067_BB_05(ev):
    assert "attendee_signup_required" not in SubmissionOrgaForm(ev).fields


def test_U067_BB_06(signup_ev):
    class NoSignupForm(SubmissionOrgaForm):
        class Meta(SubmissionOrgaForm.Meta):
            fields = [
                f
                for f in SubmissionOrgaForm.Meta.fields
                if f != "attendee_signup_required"
            ]

    form = NoSignupForm(signup_ev)
    assert "attendee_signup_required" not in form.fields
