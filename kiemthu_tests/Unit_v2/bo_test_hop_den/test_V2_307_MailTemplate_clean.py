"""V2-307 (MailTemplate.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.text
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event_id
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django.core.exceptions import ValidationError
from django.db.models.base import ModelState
from pretalx.mail.domain import placeholders as placeholders_module
from pretalx.mail.models import templates as templates_module
from pretalx.mail.models.templates import MailTemplate

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_template_bva(text, event_id, event):
    tmpl = MailTemplate.__new__(MailTemplate)
    tmpl._state = ModelState()
    tmpl.text = text
    tmpl.event_id = event_id
    tmpl._state.fields_cache["event"] = event
    return tmpl

def _stub_clean_bva(monkeypatch):
    monkeypatch.setattr(MailTemplate.__mro__[1], "clean", lambda self: None)
    monkeypatch.setattr(placeholders_module, "placeholders_for_template", lambda self: {})
    mock_validator = MagicMock()
    monkeypatch.setattr(templates_module, "validate_text_no_empty_links", mock_validator)
    return mock_validator

def test_V2_307_BB_05_boundary_zero_length_text(monkeypatch):
    validator = _stub_clean_bva(monkeypatch)
    tmpl = _make_template_bva(text="", event_id=1, event=SimpleNamespace(slug="ev"))

    assert tmpl.clean() is None
    validator.assert_not_called()

def test_V2_307_BB_06_near_boundary_one_char_text(monkeypatch):
    validator = _stub_clean_bva(monkeypatch)
    event = SimpleNamespace(slug="ev")
    tmpl = _make_template_bva(text="a", event_id=1, event=event)

    assert tmpl.clean() is None
    validator.assert_called_once_with("a", {}, event)
