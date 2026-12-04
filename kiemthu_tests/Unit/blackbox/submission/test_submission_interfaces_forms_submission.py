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


# ---- SubmissionInfoForm._prefill_initial (U111) ----


def prefill(event, initial, instance=None, access_code=None):
    fake = SimpleNamespace(event=event, access_code=access_code)
    SubmissionInfoForm._prefill_initial(fake, initial, instance=instance)
    return initial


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


# ---- SubmissionInfoForm._configure_submission_types (U196) ----


def test_U196_BB_01(ev):
    set_cfp_field(ev, "duration", visibility="required")
    SubmissionTypeFactory(event=ev)
    form = SubmissionInfoForm(ev)
    field = form.fields["submission_type"]
    assert field.widget.description_field is None
    assert field.queryset.count() == 2
    assert field.disabled is False
    assert form.fields["duration"].help_text == BASE_DURATION_HELP


def test_U196_BB_02(ev):
    set_cfp_field(ev, "duration", visibility="optional")
    st1 = SubmissionTypeFactory(event=ev)
    inst = SubmissionFactory(event=ev, state="accepted", submission_type=st1)
    form = SubmissionInfoForm(ev, instance=inst)
    field = form.fields["submission_type"]
    assert list(field.queryset) == [st1]
    assert field.disabled is True
    assert form.fields["duration"].help_text == BASE_DURATION_HELP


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


# ---- InfoForm.clean_additional_speaker (U178) ----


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


@pytest.mark.parametrize(
    "emails, max_speakers",
    [
        ([], None),
        (["a@x.org"], 3),
        (["a@x.org", "b@x.org"], 3),
        (["a@x.org"], 3),
    ],
    ids=["U178-BB-01", "U178-BB-02", "U178-BB-06", "U178-BB-08"],
)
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


def test_U178_BB_07(ev):
    msg = (
        r"This would exceed the maximum of 3 speakers per proposal\. "
        r"Currently: 1 speaker\(s\) and 0 pending invitation\(s\)\."
    )
    with pytest.raises(forms.ValidationError, match=msg):
        clean_speakers(ev, ["a@x.org", "b@x.org", "c@x.org"], 3)


# ---- SubmissionOrgaForm.__init__ (U003) ----


def test_U003_BB_01(ev):
    SubmissionTypeFactory(event=ev)
    form = SubmissionOrgaForm(ev)
    state = form.fields["state"]
    assert "draft" not in [c[0] for c in state.choices]
    assert state.initial == "submitted"
    assert {"room", "start", "end"} <= set(form.fields)
    assert not {"tags", "track", "content_locale", "slot_count"} & set(form.fields)
    assert form.fields["duration"].help_text.endswith(DURATION_HELP)


def test_U003_BB_02(ev):
    tag = TagFactory(event=ev)
    track = TrackFactory(event=ev)
    ev.content_locales = ["en", "de"]
    ev.feature_flags["present_multiple_times"] = True
    ev.save()
    inst = SubmissionFactory(event=ev, state="accepted", track=track)
    room = RoomFactory(event=ev)
    slot = TalkSlotFactory(
        submission=inst, room=room, start=at(ev, 10), end=at(ev, 10, 30)
    )
    form = SubmissionOrgaForm(ev, instance=inst)
    assert "state" not in form.fields
    assert form.fields["room"].initial == room
    assert form.fields["start"].initial == slot.local_start
    assert form.fields["end"].initial == slot.local_end
    assert list(form.fields["tags"].queryset) == [tag]
    assert form.fields["tags"].required is False
    assert "slot_count" in form.fields
    assert list(form.fields["track"].queryset) == [track]
    assert form.fields["content_locale"].choices == ev.named_content_locales
    assert form.fields["duration"].help_text == BASE_DURATION_HELP


def test_U003_BB_03(ev):
    inst = SubmissionFactory(event=ev, state="confirmed")
    form = SubmissionOrgaForm(ev, instance=inst)
    for name in ("room", "start", "end"):
        assert form.fields[name].initial is None


def test_U003_BB_04(ev):
    inst = SubmissionFactory(event=ev, state="submitted")
    form = SubmissionOrgaForm(ev, instance=inst)
    assert not {"state", "room", "start", "end"} & set(form.fields)


def test_U003_BB_05(ev):
    inst = SubmissionFactory(event=ev, title="Real", abstract="Abs")
    inst.anonymised = {"title": "Anon"}
    form = SubmissionOrgaForm(ev, instance=inst, anonymise=True)
    assert form.initial["title"] == "Anon"
    assert form.initial["abstract"] == "Abs"
    assert form.instance is not inst and form.instance.pk is None
    assert "state" not in form.fields


def test_U003_BB_06(ev):
    inst = SubmissionFactory(event=ev, title="Real")
    inst.anonymised = None
    form = SubmissionOrgaForm(ev, instance=inst, anonymise=True)
    assert form.initial["title"] == "Real"


@pytest.mark.xfail(
    reason="NGHI LỖI: anonymise=True không kiểm tra instance None (AttributeError)",
    raises=AttributeError,
    strict=True,
)
def test_U003_BB_07(ev):
    SubmissionOrgaForm(ev, anonymise=True)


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


# ---- SubmissionOrgaForm._configure_attendee_signup_required (U067) ----


@pytest.fixture
def signup_ev(ev):
    ev.feature_flags["attendee_signup"] = True
    ev.save()
    return ev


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


# ---- SubmissionOrgaForm.clean (U197) ----


def run_orga_clean(event, start=None, end=None, room=None):
    form = SubmissionOrgaForm(event)
    form.cleaned_data = {"start": start, "end": end, "room": room}
    form._errors = ErrorDict()
    form.clean()
    return form._errors


@pytest.mark.parametrize(
    "start, end, with_room",
    [
        (None, None, False),
        ((10, 0, 0), (10, 30, 0), True),
        ((10, 0, 0), None, True),
        ((10, 0, 0), (10, 0, 0), True),
        ((10, 0, 0), (10, 0, 1), True),
    ],
    ids=["U197-BB-01", "U197-BB-02", "U197-BB-03", "U197-BB-07", "U197-BB-09"],
)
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


@pytest.mark.parametrize(
    "end", [(9, 0, 0), (9, 59, 59)], ids=["U197-BB-06", "U197-BB-08"]
)
def test_orga_clean_end_before_start(ev, end):
    errors = run_orga_clean(
        ev, start=at(ev, 10), end=at(ev, *end), room=RoomFactory(event=ev)
    )
    assert errors["end"] == ["The end time has to be after the start time."]
