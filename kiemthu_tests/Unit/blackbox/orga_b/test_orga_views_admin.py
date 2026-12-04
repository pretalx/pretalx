import smtplib

import pytest
from django.urls import reverse

from pretalx.orga.views.admin import TestMailView
from tests.factories import UserFactory
from tests.utils import make_request, make_view

MOD = "pretalx.orga.views.admin"


@pytest.fixture
def mail_mocks(mocker):
    return mocker.patch(f"{MOD}.task_send_transient"), mocker.patch(f"{MOD}.messages")


def post(event, settings, admins):
    settings.ADMINS = admins
    request = make_request(event, user=UserFactory(is_administrator=True), method="post")
    return make_view(TestMailView, request).post(request)


@pytest.mark.django_db
@pytest.mark.parametrize(
    "admins",
    [["a@x.org", "b@x.org", "c@x.org"], ["a@x.org"], ["a@x.org", "b@x.org"]],
    ids=["U287-BB-01", "U287-BB-06", "U287-BB-07"],
)
def test_test_mail_success(event, settings, mail_mocks, admins):
    task, messages = mail_mocks
    response = post(event, settings, admins)
    kwargs = task.apply.call_args.kwargs["kwargs"]
    assert kwargs["to"] == admins
    assert kwargs["subject"] == "pretalx test email"
    assert kwargs["html"] is None
    msg = messages.success.call_args.args[1]
    assert msg == "Test email sent successfully to: " + ", ".join(admins)
    assert response.url == reverse("orga:admin.dashboard")


@pytest.mark.django_db
def test_U287_BB_02(event, settings, mail_mocks):
    task, messages = mail_mocks
    response = post(event, settings, [])
    assert str(messages.error.call_args.args[1]).startswith(
        "No administrator email addresses are configured."
    )
    assert response.status_code == 302
    assert response.url == reverse("orga:admin.dashboard")
    task.apply.assert_not_called()


@pytest.mark.django_db
@pytest.mark.parametrize(
    "exc, text",
    [(ConnectionRefusedError("refused"), "refused"),
     (smtplib.SMTPException("auth failed"), "auth failed")],
    ids=["U287-BB-03", "U287-BB-04"],
)
def test_test_mail_failure(event, settings, mail_mocks, exc, text):
    task, messages = mail_mocks
    task.apply.side_effect = exc
    response = post(event, settings, ["a@x.org"])
    assert messages.error.call_args.args[1] == f"Failed to send test email: {text}"
    messages.success.assert_not_called()
    assert response.url == reverse("orga:admin.dashboard")


@pytest.mark.django_db
def test_U287_BB_05(event, settings, mail_mocks):
    task, __ = mail_mocks
    task.apply.side_effect = ValueError("x")
    with pytest.raises(ValueError, match="x"):
        post(event, settings, ["a@x.org"])
