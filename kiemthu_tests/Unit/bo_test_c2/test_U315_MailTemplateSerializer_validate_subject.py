# U315 (MailTemplateSerializer.validate_subject) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.api.serializers import mail as mail_serializers


pytestmark = pytest.mark.unit


def test_mail_template_serializer_validate_subject_uses_existing_instance(monkeypatch):
    instance = SimpleNamespace(role="accept")
    event = SimpleNamespace(slug="test-event")
    calls = []

    monkeypatch.setattr(
        mail_serializers,
        "placeholders_for_template",
        lambda tpl: ["name"] if tpl is instance else [],
    )
    monkeypatch.setattr(
        mail_serializers,
        "validate_text_placeholders",
        lambda value, placeholders: calls.append((value, placeholders)),
    )

    serializer = mail_serializers.MailTemplateSerializer(
        instance=instance,
        context={
            "request": SimpleNamespace(
                event=event,
                query_params=SimpleNamespace(getlist=lambda *args: []),
            )
        },
    )

    result = serializer.validate_subject("Hello {name}")

    assert result == "Hello {name}"
    assert calls == [("Hello {name}", ["name"])]


def test_mail_template_serializer_validate_subject_creates_temp_template_without_instance(
    monkeypatch,
):
    event = SimpleNamespace(slug="test-event")
    captured = {}

    class DummyTemplate:
        def __init__(self, event=None):
            self.event = event

    monkeypatch.setattr(mail_serializers, "MailTemplate", DummyTemplate)
    monkeypatch.setattr(
        mail_serializers,
        "placeholders_for_template",
        lambda tpl: captured.setdefault("template", tpl) and ["event_name"],
    )
    monkeypatch.setattr(
        mail_serializers,
        "validate_text_placeholders",
        lambda value, placeholders: captured.setdefault(
            "validated", (value, placeholders)
        ),
    )

    serializer = mail_serializers.MailTemplateSerializer(
        context={
            "request": SimpleNamespace(
                event=event,
                query_params=SimpleNamespace(getlist=lambda *args: []),
            )
        }
    )

    result = serializer.validate_subject("Welcome to {event_name}")

    assert result == "Welcome to {event_name}"
    assert isinstance(captured["template"], DummyTemplate)
    assert captured["template"].event is event
    assert captured["validated"] == ("Welcome to {event_name}", ["event_name"])
