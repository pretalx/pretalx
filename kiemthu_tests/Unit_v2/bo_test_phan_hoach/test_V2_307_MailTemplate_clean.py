"""V2-307 (MailTemplate.clean) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.text`, `self.event_id` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-307 (MailTemplate.clean) — Bộ test Phân hoạch (Equivalence Partitioning)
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
    monkeypatch.setattr(MailTemplate.__mro__[1], "clean", lambda self: None)
    monkeypatch.setattr(
        placeholders_module, "placeholders_for_template", lambda self: {"p": "v"}
    )
    mock_validator = validator if validator is not None else MagicMock()
    monkeypatch.setattr(templates_module, "validate_text_no_empty_links", mock_validator)
    return mock_validator


def test_V2_307_BB_01_empty_text_skips_validation(monkeypatch):
    validator = _stub_clean(monkeypatch)
    tmpl = _make_template(text="", event_id=1, event=SimpleNamespace(slug="ev"))

    assert tmpl.clean() is None
    validator.assert_not_called()


def test_V2_307_BB_02_missing_event_id_skips_validation(monkeypatch):
    validator = _stub_clean(monkeypatch)
    tmpl = _make_template(text="Hello", event_id=None)

    assert tmpl.clean() is None
    validator.assert_not_called()


def test_V2_307_BB_03_valid_text_and_event_passes(monkeypatch):
    validator = _stub_clean(monkeypatch)
    event = SimpleNamespace(slug="ev")
    tmpl = _make_template(
        text="Hello [site](https://example.com)", event_id=1, event=event
    )

    assert tmpl.clean() is None
    validator.assert_called_once_with(
        "Hello [site](https://example.com)", {"p": "v"}, event
    )


def test_V2_307_BB_04_empty_link_raises_field_validation_error(monkeypatch):
    validator = MagicMock(side_effect=ValidationError("Empty link"))
    _stub_clean(monkeypatch, validator=validator)
    event = SimpleNamespace(slug="ev")
    tmpl = _make_template(text="Broken [link]()", event_id=1, event=event)

    with pytest.raises(ValidationError) as exc_info:
        tmpl.clean()

    assert exc_info.value.message_dict == {"text": ["Empty link"]}
