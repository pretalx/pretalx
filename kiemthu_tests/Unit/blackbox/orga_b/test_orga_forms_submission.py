import pytest
from i18nfield.strings import LazyI18nString

from pretalx.mail.domain.template import mail_template_by_role
from pretalx.mail.enums import MailTemplateRoles
from pretalx.orga.forms.submission import AddSpeakerForm, RemoveSpeakerForm
from pretalx.person.enums import SpeakerProfileOrigin
from tests.factories import SpeakerFactory, SubmissionFactory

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


def test_U358_BB_01():
    form = RemoveSpeakerForm(can_delete_profile=True)
    assert "delete_profile" in form.fields
    assert form.fields["delete_profile"].required is False


def test_U358_BB_02():
    form = RemoveSpeakerForm(can_delete_profile=None, data={"delete_profile": "on"})
    assert "delete_profile" not in form.fields
    assert form.is_valid() is True
    assert "delete_profile" not in form.cleaned_data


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


@pytest.mark.django_db
@pytest.mark.parametrize(
    "locales, present, count",
    [(["en", "de"], True, 2), (["en"], False, 0), (["en", "de", "fr"], True, 3)],
    ids=["U167-BB-06", "U167-BB-07", "U167-BB-08"],
)
def test_add_speaker_form_locale_boundary(event, locales, present, count):
    set_locales(event, locales)
    form = AddSpeakerForm(event=event)
    assert ("locale" in form.fields) is present
    if present:
        assert len(form.fields["locale"].choices) == count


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
