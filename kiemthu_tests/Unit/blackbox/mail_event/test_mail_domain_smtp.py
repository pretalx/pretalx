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


def test_U243_BB_01(mailers):
    assert mail_backend_for_event(make_event(smtp_use_custom=False)) is mailers.default


@pytest.mark.parametrize(
    "use_custom, force, timeout",
    [(True, False, 600), (False, True, 10)],
    ids=["U243-BB-02", "U243-BB-03"],
)
def test_mail_backend_custom(use_custom, force, timeout):
    backend = mail_backend_for_event(make_event(smtp_use_custom=use_custom), force_custom=force)
    assert isinstance(backend, CustomSMTPBackend)
    assert backend.timeout == timeout
    if not force:
        assert (backend.host, backend.port, backend.username, backend.password) == ("smtp.x.org", 587, "u", "p")
        assert (backend.use_tls, backend.use_ssl) == (True, False)


@pytest.mark.parametrize(
    "debug, to, expected",
    [
        (False, "a@pretalx.org", ["a@pretalx.org"]),
        (True, ["b@example.com", "c@localhost"], ["b@example.com", "c@localhost"]),
        (False, ["", None, "x@example.org"], []),
        (False, ["", None], []),
        (False, ["a@pretalx.org", "b@example.com"], ["a@pretalx.org"]),
    ],
    ids=["U121-BB-01", "U121-BB-02", "U121-BB-03", "U121-BB-06", "U121-BB-07"],
)
def test_filter_recipients(settings, debug, to, expected):
    settings.DEBUG = debug
    assert filter_recipients(to) == expected


@pytest.mark.xfail(reason="NGHI LỖI: to=None không được chuẩn hoá (TypeError)", strict=True)
def test_U121_BB_04():
    assert filter_recipients(None) == []


@pytest.mark.xfail(reason="NGHI LỖI: endswith('example.com') loại cả myexample.com", strict=True)
def test_U121_BB_05():
    assert filter_recipients(["x@myexample.com"]) == ["x@myexample.com"]


def test_U078_BB_01(mailers):
    assert resolve_envelope(None, "a@x.org,b@y.org") == (
        "pretalx <noreply@pretalx.org>", ["a@x.org", "b@y.org"], mailers.default,
    )


def test_U078_BB_02(mailers):
    sender, reply_to, backend = resolve_envelope(make_event(), None)
    assert sender == "Conf <noreply@pretalx.org>"
    assert reply_to == ["Conf <orga@conf.org>"]
    assert backend is mailers.default


def test_U078_BB_03():
    event = make_event(smtp_use_custom=True, mail_from="Team <team@conf.org>", reply_to="help@conf.org")
    sender, reply_to, backend = resolve_envelope(event, ["x@y.org"])
    assert sender == "Conf <team@conf.org>"
    assert reply_to == ["x@y.org"]
    assert isinstance(backend, CustomSMTPBackend)


def test_U078_BB_04():
    event = make_event(smtp_use_custom=True, mail_from="", reply_to="help@conf.org")
    sender, reply_to, backend = resolve_envelope(event, "")
    assert sender == "Conf <noreply@pretalx.org>"
    assert reply_to == ["Conf <help@conf.org>"]
    assert isinstance(backend, CustomSMTPBackend)


@pytest.mark.xfail(reason="NGHI LỖI: event.email rỗng tạo Reply-To 'Conf <>'", strict=True)
def test_U078_BB_05(mailers):
    event = make_event()
    event.email = ""
    assert resolve_envelope(event, None)[1] == []


@pytest.mark.xfail(reason="NGHI LỖI: reply_to rỗng được bọc thành ['Conf <>']", strict=True)
def test_U078_BB_06():
    event = make_event(smtp_use_custom=True, mail_from="team@conf.org", reply_to="")
    assert resolve_envelope(event, None)[1] == []


def test_U078_BB_07(mailers):
    assert resolve_envelope(None, None)[1] == []


def test_U078_BB_08(mailers):
    assert resolve_envelope(make_event(), "a@x.org,,b@y.org")[1] == ["a@x.org", "b@y.org"]


PAYLOAD = {"subject": "S", "body": "B", "html": None}


@pytest.mark.parametrize(
    "to, expected_to",
    [(["a@pretalx.org", "b@pretalx.org"], ["a@pretalx.org", "b@pretalx.org"]), ("a@pretalx.org", ["a@pretalx.org"])],
    ids=["U354-BB-01", "U354-BB-06"],
)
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


def test_U354_BB_05(mocker, mailers):
    envelope = mocker.patch.object(smtp, "resolve_envelope")
    build = mocker.patch.object(smtp, "build_message")
    assert deliver_payload(event=None, to="x@example.com", **PAYLOAD) is None
    assert not envelope.called and not build.called and not mailers.default.send_messages.called


def test_U354_BB_04(mocker, mailers):
    mocker.patch.object(smtp, "build_message")
    mailers.default.send_messages.side_effect = SMTPException("boom")
    with pytest.raises(SMTPException):
        deliver_payload(event=None, to="a@pretalx.org", **PAYLOAD)
