# U284 (render_to_mail) — Bộ test Phân hoạch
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
