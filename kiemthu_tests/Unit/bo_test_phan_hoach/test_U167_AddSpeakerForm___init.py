# U167 (AddSpeakerForm.__init__) — Bộ test Phân hoạch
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
def test_U167_BB_01(event):
    set_locales(event, ["en", "de"])
    set_template(
        event, MailTemplateRoles.NEW_SPEAKER_INVITE,
        {"en": "{event_name} invite"}, {"en": "Hi"},
    )
    form = AddSpeakerForm(event=event)
    widget = form.fields["speaker"].widget
    assert form.invite_role == MailTemplateRoles.NEW_SPEAKER_INVITE
    assert widget.remote_url == event.orga_urls.speaker_search
    assert form.fields["locale"].choices == event.named_locales
    assert form.fields["locale"].initial == "en"
    assert form.fields["invite_subject"].initial == "Demo invite"
    assert "data-existing-selectable" not in widget.attrs
    assert form.created_profile is False


@pytest.mark.django_db
def test_U167_BB_02(event):
    set_locales(event, ["en", "de"])
    event.locale = "fr"
    form = AddSpeakerForm(event=event, standalone=True)
    attrs = form.fields["speaker"].widget.attrs
    assert attrs["data-existing-selectable"] == "false"
    assert str(attrs["data-existing-note"]) == "This speaker already exists."
    assert form.fields["send_invite"].initial is True
    assert form.invite_role == MailTemplateRoles.STANDALONE_SPEAKER_INVITE
    expected = form._render_invite("fr")
    assert form.fields["invite_subject"].initial == expected["subject"]
    assert form.fields["invite_text"].initial == expected["text"]


@pytest.mark.django_db
def test_U167_BB_03(event):
    form = AddSpeakerForm(event=event, data={"speaker": "a@x.org"})
    assert form.fields["invite_subject"].initial is None
    assert form.fields["invite_text"].initial is None


@pytest.mark.django_db
def test_U167_BB_04(event):
    set_locales(event, [])
    form = AddSpeakerForm(event=event)
    assert "locale" not in form.fields


def test_U167_BB_05():
    # Bảng mong đợi chính hành vi AttributeError (ghi chú NGHI LỖI về thiết kế)
    with pytest.raises(AttributeError):
        AddSpeakerForm(event=None)
