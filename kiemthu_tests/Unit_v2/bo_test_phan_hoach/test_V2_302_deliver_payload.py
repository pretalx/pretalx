"""V2-302 (deliver_payload) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: to (sau filter_recipients), event, backend.send_messages (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U354 (deliver_payload) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('to, expected_to', [(['a@pretalx.org', 'b@pretalx.org'], ['a@pretalx.org', 'b@pretalx.org'])], ids=['U354-BB-01'])
def test_deliver_payload_global(mocker, mailers, to, expected_to):
    build = mocker.patch.object(smtp, "build_message")
    deliver_payload(event=None, to=to, **PAYLOAD)
    assert build.call_args.kwargs["to"] == expected_to
    assert build.call_args.kwargs["sender"] == "pretalx <noreply@pretalx.org>"
    mailers.default.send_messages.assert_called_once_with([build.return_value])


def test_U354_BB_02(mocker):
    backend_cls = mocker.patch.object(smtp, "CustomSMTPBackend")
    build = mocker.patch.object(smtp, "build_message")
    attachments = [{"name": "a.txt", "content": "x", "content_type": "text/plain"}]
    deliver_payload(
        event=make_event(smtp_use_custom=True, mail_from="team@conf.org"), to=["a@pretalx.org"],
        cc=["c@x.org"], bcc=["b@x.org"], attachments=attachments, **PAYLOAD,
    )
    kwargs = build.call_args.kwargs
    assert (kwargs["cc"], kwargs["bcc"], kwargs["attachments"]) == (["c@x.org"], ["b@x.org"], attachments)
    backend_cls.return_value.send_messages.assert_called_once_with([build.return_value])


@pytest.mark.parametrize("to", ["x@example.com"], ids=["U354-BB-03"])
def test_deliver_payload_filtered(mocker, mailers, to):
    envelope = mocker.patch.object(smtp, "resolve_envelope")
    build = mocker.patch.object(smtp, "build_message")
    assert deliver_payload(event=None, to=to, **PAYLOAD) is None
    envelope.assert_not_called()
    build.assert_not_called()
    mailers.default.send_messages.assert_not_called()


def test_U354_BB_04(mocker, mailers):
    mocker.patch.object(smtp, "build_message")
    mailers.default.send_messages.side_effect = SMTPException("boom")
    with pytest.raises(SMTPException):
        deliver_payload(event=None, to="a@pretalx.org", **PAYLOAD)
