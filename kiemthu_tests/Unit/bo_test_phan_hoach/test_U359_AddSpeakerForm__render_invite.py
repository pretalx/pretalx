# U359 (AddSpeakerForm._render_invite) — Bộ test Phân hoạch
import pytest
from i18nfield.strings import LazyI18nString
from pretalx.mail.domain.template import mail_template_by_role
from pretalx.mail.enums import MailTemplateRoles
from pretalx.orga.forms.submission import AddSpeakerForm, RemoveSpeakerForm
from pretalx.person.enums import SpeakerProfileOrigin
from tests.factories import SpeakerFactory, SubmissionFactory
from tests.factories import EventFactory, TeamFactory, UserFactory
from tests.utils import make_orga_user


@pytest.fixture
def event():
    return EventFactory(name="Demo")

@pytest.fixture
def orga_user(event):
    return make_orga_user(event)

@pytest.fixture
def make_reviewer(event):
    """Tạo user thuộc một team reviewer của event."""

    def _make(tracks=(), user=None, **team_kwargs):
        team_kwargs.setdefault("can_change_submissions", False)
        team = TeamFactory(
            organiser=event.organiser, all_events=True, is_reviewer=True, **team_kwargs
        )
        user = user or UserFactory()
        team.members.add(user)
        if tracks:
            team.limit_tracks.set(tracks)
        return user

    return _make


MOD = "pretalx.orga.forms.submission"

def set_locales(event, locales, locale="en"):
    event.locales = locales
    event.locale = locale
    event.save()
    event.__dict__.pop("named_locales", None)

def set_template(event, role, subject, text):
    tpl = mail_template_by_role(event, role)
    tpl.subject = LazyI18nString(subject)
    tpl.text = LazyI18nString(text)
    tpl.save()

def _bound_form(event, data):
    form = AddSpeakerForm(event=event, data={})
    form.cleaned_data = data
    return form


@pytest.mark.django_db
def test_U359_BB_01(event):
    set_template(
        event, MailTemplateRoles.NEW_SPEAKER_INVITE,
        {"en": "{event_name} invite", "de": "{event_name} Einladung"},
        {"en": "Hi {event_name}", "de": "Hallo {event_name}"},
    )
    form = AddSpeakerForm(event=event)
    result = form._render_invite("de")
    assert result == {"subject": "Demo Einladung", "text": "Hallo Demo"}
    assert isinstance(result["subject"], str) and isinstance(result["text"], str)


@pytest.mark.django_db
def test_U359_BB_02(event):
    set_template(
        event, MailTemplateRoles.NEW_SPEAKER_INVITE,
        {"en": "x"}, {"en": "About {submission_title} {foo}"},
    )
    sub = SubmissionFactory(event=event, title="My Talk")
    form = AddSpeakerForm(event=event, submission=sub)
    assert form._render_invite("en")["text"] == "About My Talk {foo}"


@pytest.mark.django_db
def test_U359_BB_03(event):
    set_template(event, MailTemplateRoles.NEW_SPEAKER_INVITE, {"en": "Invite"}, {"en": "t"})
    form = AddSpeakerForm(event=event)
    assert form._render_invite("xx")["subject"] == "Invite"
