# U284 (render_to_mail) — Bộ test Biên & Cận biên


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
@pytest.mark.parametrize('length, expected', [(200, 'a' * 200), (199, 'a' * 199), (201, 'a' * 198 + '…')], ids=['U284-BB-04', 'U284-BB-05', 'U284-BB-06'])
def test_render_to_mail_subject_length(length, expected):
    mail = render_to_mail(subject_template="a" * length, text_template="x")
    assert mail.subject == expected
