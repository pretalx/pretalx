# U353 (render_template_to_mail) — Bộ test Phân hoạch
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
from tests.factories import EventFactory, OrganiserFactory, UserFactory


@pytest.fixture
def organiser(db):
    return OrganiserFactory()

@pytest.fixture
def event(organiser):
    return EventFactory(organiser=organiser, name="Conf")

@pytest.fixture
def user(db):
    return UserFactory()


F = FormattedString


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
