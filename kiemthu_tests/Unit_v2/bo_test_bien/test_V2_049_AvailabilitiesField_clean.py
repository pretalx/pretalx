"""V2-049 (AvailabilitiesField.clean) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `value` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-049 (AvailabilitiesField.clean) — Bộ test Hộp đen: Biên & Cận biên
import json
from types import SimpleNamespace
import pytest
from django.forms import CharField, ValidationError
from pretalx.common.forms import fields as fields_module
from pretalx.common.forms.fields import AvailabilitiesField

pytestmark = pytest.mark.unit


def _make_field(monkeypatch, required=True):
    monkeypatch.setattr(fields_module, "Availability", lambda **kw: SimpleNamespace(**kw))
    monkeypatch.setattr(CharField, "clean", lambda self, val: val or "")

    field = AvailabilitiesField.__new__(AvailabilitiesField)
    field.event = SimpleNamespace(id=5)
    field.required = required
    field.error_messages = {"required_availability": "Availability required"}
    field._parse_availabilities_json = lambda v: json.loads(v)["availabilities"]
    field._validate_availability = lambda raw: None
    return field


def test_V2_049_BB_07_list_len_0_optional(monkeypatch):
    field = _make_field(monkeypatch, required=False)
    assert field.clean([]) == []


def test_V2_049_BB_08_list_len_0_required(monkeypatch):
    field = _make_field(monkeypatch, required=True)
    with pytest.raises(ValidationError) as exc:
        field.clean([])
    assert exc.value.code == "required_availability"


def test_V2_049_BB_09_list_len_1(monkeypatch):
    field = _make_field(monkeypatch, required=True)
    res = field.clean([{"start": "s1", "end": "e1"}])
    assert len(res) == 1


def test_V2_049_BB_10_list_len_2(monkeypatch):
    field = _make_field(monkeypatch, required=True)
    res = field.clean([{"start": "s1", "end": "e1"}, {"start": "s2", "end": "e2"}])
    assert len(res) == 2


def test_V2_049_BB_11_empty_str_len_0(monkeypatch):
    field = _make_field(monkeypatch, required=False)
    assert field.clean("") == []
