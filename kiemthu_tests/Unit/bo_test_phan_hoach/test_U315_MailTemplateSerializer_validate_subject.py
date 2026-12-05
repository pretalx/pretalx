# U315 (MailTemplateSerializer.validate_subject) — Bộ test Phân hoạch
import pytest
from django.core.exceptions import ValidationError
from pretalx.api.serializers.mail import MailTemplateSerializer
from pretalx.mail.domain import context as _mail_context  # noqa: F401  (đăng ký placeholder cơ bản qua signal)
from pretalx.mail.enums import MailTemplateRoles
from tests.factories import EventFactory
from tests.utils import make_api_request


@pytest.mark.django_db
def test_U315_BB_01():
    event = EventFactory()
    ser = MailTemplateSerializer(context={"request": make_api_request(event=event)})
    assert ser.validate_subject("Hello") == "Hello"


@pytest.mark.django_db
def test_U315_BB_02():
    event = EventFactory()
    tpl = event.mail_templates.get(role=MailTemplateRoles.SUBMISSION_ACCEPT)
    ser = MailTemplateSerializer(instance=tpl, context={"request": make_api_request(event=event)})
    assert ser.validate_subject("Welcome to {event_name}") == "Welcome to {event_name}"


@pytest.mark.django_db
@pytest.mark.parametrize(
    "value, match",
    [
        ("Hi {foo_bar}", r"Unknown placeholder! \{foo_bar\}"),
        ("Hi {event name", "Invalid email template!"),
    ],
    ids=["U315-BB-03", "U315-BB-04"],
)
def test_validate_subject_errors(value, match):
    event = EventFactory()
    ser = MailTemplateSerializer(context={"request": make_api_request(event=event)})
    with pytest.raises(ValidationError, match=match):
        ser.validate_subject(value)
