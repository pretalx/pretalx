# U003 (SubmissionOrgaForm.__init__) — Bộ test Biên & Cận biên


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


def test_U003_BB_08(ev):
    ev.content_locales = ["en"]
    ev.save()
    assert "content_locale" not in SubmissionOrgaForm(ev).fields


def test_U003_BB_09(ev):
    form = SubmissionOrgaForm(ev)
    assert form.fields["duration"].help_text == BASE_DURATION_HELP


def test_U003_BB_10(ev):
    ev.content_locales = ["en", "de"]
    ev.save()
    form = SubmissionOrgaForm(ev)
    assert form.fields["content_locale"].choices == ev.named_content_locales


def test_U003_BB_11(ev):
    SubmissionTypeFactory(event=ev)
    form = SubmissionOrgaForm(ev)
    assert form.fields["duration"].help_text == BASE_DURATION_HELP + DURATION_HELP
