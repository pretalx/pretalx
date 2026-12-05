# U196 (SubmissionInfoForm._configure_submission_types) — Bộ test Biên & Cận biên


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


def test_U196_BB_03(ev):
    set_cfp_field(ev, "duration", visibility="optional")
    st3 = SubmissionTypeFactory(event=ev)
    ac = SubmitterAccessCodeFactory(event=ev)
    ac.submission_types.add(st3)
    form = SubmissionInfoForm(ev, access_code=ac)
    assert form.initial["submission_type"] == st3
    assert form.fields["submission_type"].disabled is True
    assert form.fields["duration"].help_text == BASE_DURATION_HELP + DURATION_HELP


def test_U196_BB_04(ev):
    SubmissionTypeFactory(event=ev)
    ev.submission_types.update(deadline=timezone.now() - dt.timedelta(days=1))
    form = SubmissionInfoForm(ev)
    assert form.fields["submission_type"].queryset.count() == 0


def test_U196_BB_05(ev):
    set_cfp_field(ev, "duration", visibility="optional")
    form = SubmissionInfoForm(ev)
    assert "submission_type" not in form.fields
    assert form.default_values["submission_type"] == ev.cfp.default_type
    assert form.fields["duration"].help_text == BASE_DURATION_HELP


def test_U196_BB_06(ev):
    set_cfp_field(ev, "duration", visibility="optional")
    SubmissionTypeFactory(event=ev)
    form = SubmissionInfoForm(ev)
    assert form.fields["submission_type"].queryset.count() == 2
    assert form.fields["duration"].help_text == BASE_DURATION_HELP + DURATION_HELP
