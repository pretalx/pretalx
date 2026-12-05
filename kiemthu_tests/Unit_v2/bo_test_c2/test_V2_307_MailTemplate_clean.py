# V2-307 (MailTemplate.clean) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.core.exceptions import ValidationError
from django.db.models.base import ModelState

from pretalx.mail.domain import placeholders as placeholders_module
from pretalx.mail.models import templates as templates_module
from pretalx.mail.models.templates import MailTemplate

pytestmark = pytest.mark.unit


def _make_template(text, event_id, event=None):
    tmpl = MailTemplate.__new__(MailTemplate)
    tmpl._state = ModelState()
    tmpl.text = text
    tmpl.event_id = event_id
    if event is not None:
        tmpl._state.fields_cache["event"] = event
    return tmpl


def _stub_clean(monkeypatch, validator=None):
    super_mock = MagicMock()
    monkeypatch.setattr(MailTemplate.__mro__[1], "clean", super_mock)
    monkeypatch.setattr(
        placeholders_module, "placeholders_for_template", lambda self: ["PH"]
    )
    mock_validator = validator if validator is not None else MagicMock()
    monkeypatch.setattr(templates_module, "validate_text_no_empty_links", mock_validator)
    return super_mock, mock_validator


def test_V2_307_C2_branch_L109_true_skip_when_empty(monkeypatch):
    """Phủ nhánh L109->L110 (Đúng): not self.text hoặc not self.event_id."""
    super_mock, validator = _stub_clean(monkeypatch)
    tmpl = _make_template(text="", event_id=1)

    assert tmpl.clean() is None
    super_mock.assert_called_once()
    validator.assert_not_called()


def test_V2_307_C2_branch_L109_false_validate_ok(monkeypatch):
    """Phủ nhánh L109->L111 (Sai) không lỗi."""
    super_mock, validator = _stub_clean(monkeypatch)
    event = SimpleNamespace(slug="ev")
    tmpl = _make_template(text="Valid text", event_id=5, event=event)

    assert tmpl.clean() is None
    super_mock.assert_called_once()
    validator.assert_called_once_with("Valid text", ["PH"], event)


def test_V2_307_C2_branch_L115_except_validation_error(monkeypatch):
    """Phủ nhánh L109->L111 (Sai) và nhánh except ValidationError (L115->L116)."""
    validator = MagicMock(side_effect=ValidationError(["Bad link 1", "Bad link 2"]))
    super_mock, _ = _stub_clean(monkeypatch, validator=validator)
    event = SimpleNamespace(slug="ev")
    tmpl = _make_template(text="[x]()", event_id=5, event=event)

    with pytest.raises(ValidationError) as exc_info:
        tmpl.clean()

    super_mock.assert_called_once()
    assert exc_info.value.message_dict == {"text": ["Bad link 1", "Bad link 2"]}
