import pytest
from django.utils.safestring import mark_safe

from pretalx.common.exceptions import SendMailException
from pretalx.common.text.formatting import FormattedString
from pretalx.mail.domain.recipient import Recipient
from pretalx.mail.domain.render import (
    assert_rendered,
    render_template_to_mail,
    render_to_mail,
)
from pretalx.mail.models import MailTemplate
from tests.factories import EventFactory, MailTemplateFactory, SpeakerFactory

F = FormattedString


@pytest.mark.parametrize(
    "subject, text, html",
    [(F("S"), F("T"), None), (mark_safe("S"), F("T"), mark_safe("<p>T</p>"))],
    ids=["U189-BB-01", "U189-BB-02"],
)
def test_assert_rendered_ok(subject, text, html):
    assert assert_rendered(subject, text, html) is None


@pytest.mark.parametrize(
    "subject, text, html, message",
    [
        ("S", F("T"), None, "Mail subject must be a FormattedString or SafeString, got str."),
        (None, F("T"), None, "Mail subject must be a FormattedString or SafeString, got NoneType."),
        (F("S"), "T", None, "Mail text must be a FormattedString or SafeString, got str."),
        (F("S"), F("T"), "<p>", "Mail text_html must be a FormattedString or SafeString or None, got str."),
    ],
    ids=["U189-BB-03", "U189-BB-04", "U189-BB-05", "U189-BB-06"],
)
def test_assert_rendered_error(subject, text, html, message):
    with pytest.raises(TypeError) as exc:
        assert_rendered(subject, text, html)
    assert str(exc.value) == message


@pytest.mark.django_db
def test_U284_BB_01():
    mail = render_to_mail(subject_template="Reset", text_template="Click", event=None)
    assert mail.pk is None and mail.event is None and mail.locale is None
    assert isinstance(mail.subject, FormattedString) and mail.subject == "Reset"
    assert mail.text == "Click"
    assert "Click" in mail.text_html


@pytest.mark.django_db
def test_U284_BB_02():
    event = EventFactory(name="Conf", locales=["en", "de"])
    speaker = SpeakerFactory(event=event, name="Alice Speaker")
    mail = render_to_mail(
        subject_template="{event_name}" + "a" * 200, text_template="Hi {name}",
        event=event, locale="de", context_kwargs={"user": Recipient(speaker)},
    )
    assert mail.subject == "Conf" + "a" * 194 + "…" and len(mail.subject) == 199
    assert speaker.get_display_name() in mail.text
    assert mail.event == event and mail.locale == "de"


@pytest.mark.django_db
def test_U284_BB_03():
    with pytest.raises(SendMailException, match="Experienced KeyError when rendering email text: "):
        render_to_mail(subject_template="{khong_co}", text_template="x", event=EventFactory())


@pytest.mark.django_db
@pytest.mark.parametrize(
    "length, expected",
    [(200, "a" * 200), (199, "a" * 199), (201, "a" * 198 + "…")],
    ids=["U284-BB-04", "U284-BB-05", "U284-BB-06"],
)
def test_render_to_mail_subject_length(length, expected):
    mail = render_to_mail(subject_template="a" * length, text_template="x")
    assert mail.subject == expected


@pytest.mark.django_db
@pytest.mark.parametrize(
    "reply_to, bcc",
    [("r@x.org", "b@x.org"), ("", "")],
    ids=["U353-BB-01", "U353-BB-02"],
)
def test_render_template_to_mail(reply_to, bcc):
    template = MailTemplateFactory(subject="S", text="T", reply_to=reply_to, bcc=bcc)
    mail = render_template_to_mail(template, locale="en")
    assert mail.template == template and mail.event == template.event
    assert mail.reply_to == reply_to and mail.bcc == bcc
    assert mail.subject == "S" and mail.pk is None


@pytest.mark.django_db
def test_U353_BB_03():
    template = MailTemplate(event=EventFactory(), subject="S", text="T")
    with pytest.raises(ValueError) as exc:
        render_template_to_mail(template)
    assert str(exc.value) == (
        "render_template_to_mail requires a saved MailTemplate; "
        "use render_to_mail for ad-hoc subject/text strings."
    )
