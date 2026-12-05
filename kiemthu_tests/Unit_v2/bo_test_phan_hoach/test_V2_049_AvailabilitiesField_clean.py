"""V2-049 (AvailabilitiesField.clean) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `value`, `self.required` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-049 (AvailabilitiesField.clean) — Bộ test Hộp đen: Phân hoạch
import json
from types import SimpleNamespace
import pytest
from django.forms import CharField, ValidationError
from pretalx.common.forms import fields as fields_module
from pretalx.common.forms.fields import AvailabilitiesField

pytestmark = pytest.mark.unit


def _make_field(monkeypatch, required=True, validate_fn=None):
    monkeypatch.setattr(fields_module, "Availability", lambda **kw: SimpleNamespace(**kw))
    monkeypatch.setattr(CharField, "clean", lambda self, val: val or "")

    field = AvailabilitiesField.__new__(AvailabilitiesField)
    field.event = SimpleNamespace(id=5)
    field.required = required
    field.error_messages = {"required_availability": "Availability required"}
    field._parse_availabilities_json = lambda v: json.loads(v)["availabilities"]
    field._validate_availability = validate_fn or (lambda raw: None)
    return field


def test_V2_049_BB_01_list_input(monkeypatch):
    field = _make_field(monkeypatch, required=True)
    res = field.clean([{"start": "s1", "end": "e1"}])
    assert len(res) == 1
    assert res[0] == SimpleNamespace(event_id=5, start="s1", end="e1")


def test_V2_049_BB_02_dict_input(monkeypatch):
    field = _make_field(monkeypatch, required=False)
    res = field.clean({"availabilities": [{"start": "s1", "end": "e1"}]})
    assert len(res) == 1
    assert res[0].event_id == 5


def test_V2_049_BB_03_json_str_input(monkeypatch):
    field = _make_field(monkeypatch, required=False)
    res = field.clean('{"availabilities": [{"start": "s1", "end": "e1"}]}')
    assert len(res) == 1
    assert res[0].start == "s1"


def test_V2_049_BB_04_empty_string_not_required(monkeypatch):
    field = _make_field(monkeypatch, required=False)
    assert field.clean("") == []


def test_V2_049_BB_05_empty_list_required_raises(monkeypatch):
    field = _make_field(monkeypatch, required=True)
    with pytest.raises(ValidationError) as exc:
        field.clean([])
    assert exc.value.code == "required_availability"


def test_V2_049_BB_06_invalid_item_raises(monkeypatch):
    def _bad(_raw):
        raise ValidationError("bad")

    field = _make_field(monkeypatch, required=False, validate_fn=_bad)
    with pytest.raises(ValidationError, match="bad"):
        field.clean([{"bad": 1}])
