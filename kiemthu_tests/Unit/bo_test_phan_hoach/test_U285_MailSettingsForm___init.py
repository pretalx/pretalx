# U285 (MailSettingsForm.__init__) — Bộ test Phân hoạch
import pytest
from pretalx.mail.interfaces.forms.config import MailSettingsForm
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


pytestmark = pytest.mark.django_db

STARS = "*" * 24

VALID = {
    "smtp_use_custom": "on",
    "smtp_host": "smtp.x.org",
    "mail_from": "a@x.org",
    "smtp_use_tls": "on",
}

def make_form(event, stored="old", data=None):
    event.mail_settings = {**(event.mail_settings or {}), "smtp_password": stored}
    return MailSettingsForm(data=data, obj=event, event=event, locales=event.locales)


@pytest.mark.parametrize(
    "stored, initial",
    [("", ("", None)), ("secret", (STARS,))],
    ids=["U285-BB-01", "U285-BB-02"],
)
def test_init(event, stored, initial):
    form = make_form(event, stored)
    assert form.stored_password == stored
    assert form.fields["smtp_password"].initial in initial
