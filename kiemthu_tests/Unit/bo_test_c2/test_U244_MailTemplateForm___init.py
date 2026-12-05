# U244 (MailTemplateForm.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.forms.mixins import ReadOnlyFlag
from pretalx.mail.interfaces.forms.template import MailTemplateForm


pytestmark = pytest.mark.unit

def _stub_super_init(monkeypatch, *, instance_event_id=None):
    captured = {}

    def fake_super_init(self, *args, **kwargs):
        captured["kwargs"] = kwargs
        self.instance = SimpleNamespace(event_id=instance_event_id, event=None)
        self.fields = {
            "subject": SimpleNamespace(required=False),
            "text": SimpleNamespace(required=False),
        }

    monkeypatch.setattr(ReadOnlyFlag, "__init__", fake_super_init)
    return captured


def test_mail_template_form_init_requires_event():
    with pytest.raises(TypeError, match="requires `event`"):
        MailTemplateForm()


def test_mail_template_form_init_sets_event_and_required_fields(monkeypatch):
    captured = _stub_super_init(monkeypatch, instance_event_id=None)
    event = SimpleNamespace(locales=["en", "de"])

    form = MailTemplateForm(event=event)

    assert form.event is event
    assert captured["kwargs"]["locales"] == ["en", "de"]
    assert form.instance.event is event
    assert form.fields["subject"].required is True
    assert form.fields["text"].required is True


def test_mail_template_form_init_preserves_existing_instance_event(monkeypatch):
    _stub_super_init(monkeypatch, instance_event_id=42)
    event = SimpleNamespace(locales=["en"])

    form = MailTemplateForm(event=event)

    assert form.instance.event is None
