"""V2-307 (MailTemplate.clean) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.text` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-307 (MailTemplate.clean) — Bộ test Giá trị biên & Cận biên (BVA)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.db.models.base import ModelState

from pretalx.mail.domain import placeholders as placeholders_module
from pretalx.mail.models import templates as templates_module
from pretalx.mail.models.templates import MailTemplate

pytestmark = pytest.mark.unit


def _make_template(text, event_id, event):
    tmpl = MailTemplate.__new__(MailTemplate)
    tmpl._state = ModelState()
    tmpl.text = text
    tmpl.event_id = event_id
    tmpl._state.fields_cache["event"] = event
    return tmpl


def _stub_clean(monkeypatch):
    monkeypatch.setattr(MailTemplate.__mro__[1], "clean", lambda self: None)
    monkeypatch.setattr(placeholders_module, "placeholders_for_template", lambda self: {})
    mock_validator = MagicMock()
    monkeypatch.setattr(templates_module, "validate_text_no_empty_links", mock_validator)
    return mock_validator


def test_V2_307_BB_05_boundary_zero_length_text(monkeypatch):
    validator = _stub_clean(monkeypatch)
    tmpl = _make_template(text="", event_id=1, event=SimpleNamespace(slug="ev"))

    assert tmpl.clean() is None
    validator.assert_not_called()


def test_V2_307_BB_06_near_boundary_one_char_text(monkeypatch):
    validator = _stub_clean(monkeypatch)
    event = SimpleNamespace(slug="ev")
    tmpl = _make_template(text="a", event_id=1, event=event)

    assert tmpl.clean() is None
    validator.assert_called_once_with("a", {}, event)
