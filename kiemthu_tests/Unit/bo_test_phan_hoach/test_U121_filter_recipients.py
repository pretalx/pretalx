# U121 (filter_recipients) — Bộ test Phân hoạch
from smtplib import SMTPException
from types import SimpleNamespace
import pytest
from pretalx.mail.domain import smtp
from pretalx.mail.domain.smtp import (
    deliver_payload,
    filter_recipients,
    mail_backend_for_event,
    resolve_envelope,
)
from pretalx.mail.smtp import CustomSMTPBackend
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


SMTP_BACKEND = "django.core.mail.backends.smtp.EmailBackend"

@pytest.fixture(autouse=True)
def _mail_settings(settings):
    settings.DEBUG = False
    settings.MAILERS = {"default": {"BACKEND": SMTP_BACKEND}}
    settings.MAIL_FROM = "noreply@pretalx.org"

def make_event(**mail_settings):
    base = {
        "smtp_use_custom": False, "smtp_host": "smtp.x.org", "smtp_port": 587,
        "smtp_username": "u", "smtp_password": "p", "smtp_use_tls": True,
        "smtp_use_ssl": False, "mail_from": "", "reply_to": "",
    }
    base.update(mail_settings)
    return SimpleNamespace(name="Conf", email="orga@conf.org", mail_settings=base)

@pytest.fixture
def mailers(mocker):
    return mocker.patch.object(smtp, "mailers")

PAYLOAD = {"subject": "S", "body": "B", "html": None}


@pytest.mark.parametrize('debug, to, expected', [(False, 'a@pretalx.org', ['a@pretalx.org']), (True, ['b@example.com', 'c@localhost'], ['b@example.com', 'c@localhost']), (False, ['', None, 'x@example.org'], [])], ids=['U121-BB-01', 'U121-BB-02', 'U121-BB-03'])
def test_filter_recipients(settings, debug, to, expected):
    settings.DEBUG = debug
    assert filter_recipients(to) == expected


@pytest.mark.xfail(reason="NGHI LỖI: to=None không được chuẩn hoá (TypeError)", strict=True)
def test_U121_BB_04():
    assert filter_recipients(None) == []


@pytest.mark.xfail(reason="NGHI LỖI: endswith('example.com') loại cả myexample.com", strict=True)
def test_U121_BB_05():
    assert filter_recipients(["x@myexample.com"]) == ["x@myexample.com"]
