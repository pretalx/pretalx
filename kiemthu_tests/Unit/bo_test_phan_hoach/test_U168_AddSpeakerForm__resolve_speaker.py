# U168 (AddSpeakerForm._resolve_speaker) — Bộ test Phân hoạch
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
def test_U168_BB_01(event, mocker):
    p = SpeakerFactory(event=event)
    by_email = mocker.patch(f"{MOD}.speaker_by_email")
    create = mocker.patch(f"{MOD}.create_speaker_profile")
    form = _bound_form(event, {"speaker": p, "email": "x@y.org"})
    assert form._resolve_speaker(None) == p
    assert form.created_profile is False
    by_email.assert_not_called()
    create.assert_not_called()


@pytest.mark.django_db
def test_U168_BB_02(event, mocker):
    e = SpeakerFactory(event=event, user=None, email="a@x.org", origin=SpeakerProfileOrigin.ORGA)
    create = mocker.patch(f"{MOD}.create_speaker_profile")
    form = _bound_form(event, {"speaker": None, "email": "A@X.org"})
    assert form._resolve_speaker(None) == e
    assert form.created_profile is False
    create.assert_not_called()


@pytest.mark.django_db
def test_U168_BB_03(event, orga_user, mocker):
    create = mocker.patch(f"{MOD}.create_speaker_profile")
    data = {"speaker": None, "email": "new@x.org", "name": "Ann", "locale": "de"}
    form = _bound_form(event, data)
    assert form._resolve_speaker(orga_user) is create.return_value
    create.assert_called_once_with(
        event, name="Ann", email="new@x.org", locale="de", log_user=orga_user
    )
    assert form.created_profile is True


@pytest.mark.django_db
def test_U168_BB_04(event, mocker):
    create = mocker.patch(f"{MOD}.create_speaker_profile")
    form = _bound_form(event, {"speaker": None, "email": "", "name": "", "locale": ""})
    form._resolve_speaker(None)
    create.assert_called_once_with(event, name=None, email=None, locale=None, log_user=None)
    assert form.created_profile is True
