"""V2-302 (deliver_payload) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: to (sau filter_recipients) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U354 (deliver_payload) — Bộ test Biên & Cận biên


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


def test_U354_BB_05(mocker, mailers):
    envelope = mocker.patch.object(smtp, "resolve_envelope")
    build = mocker.patch.object(smtp, "build_message")
    assert deliver_payload(event=None, to="x@example.com", **PAYLOAD) is None
    assert not envelope.called and not build.called and not mailers.default.send_messages.called


@pytest.mark.parametrize('to, expected_to', [('a@pretalx.org', ['a@pretalx.org'])], ids=['U354-BB-06'])
def test_deliver_payload_global(mocker, mailers, to, expected_to):
    build = mocker.patch.object(smtp, "build_message")
    deliver_payload(event=None, to=to, **PAYLOAD)
    assert build.call_args.kwargs["to"] == expected_to
    assert build.call_args.kwargs["sender"] == "pretalx <noreply@pretalx.org>"
    mailers.default.send_messages.assert_called_once_with([build.return_value])
