"""V2-081 (resolve_envelope) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: reply_to (tham số) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U078 (resolve_envelope) — Bộ test Biên & Cận biên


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


def test_U078_BB_07(mailers):
    assert resolve_envelope(None, None)[1] == []


def test_U078_BB_08(mailers):
    assert resolve_envelope(make_event(), "a@x.org,,b@y.org")[1] == ["a@x.org", "b@y.org"]
