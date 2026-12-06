"""V2-049 (AvailabilitiesField.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): value
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.required
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import json
from types import SimpleNamespace
import pytest
from django.forms import CharField, ValidationError
from pretalx.common.forms import fields as fields_module
from pretalx.common.forms.fields import AvailabilitiesField

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_field_bva(monkeypatch, required=True):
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
    field = _make_field_bva(monkeypatch, required=False)
    assert field.clean([]) == []

def test_V2_049_BB_08_list_len_0_required(monkeypatch):
    field = _make_field_bva(monkeypatch, required=True)
    with pytest.raises(ValidationError) as exc:
        field.clean([])
    assert exc.value.code == "required_availability"

def test_V2_049_BB_09_list_len_1(monkeypatch):
    field = _make_field_bva(monkeypatch, required=True)
    res = field.clean([{"start": "s1", "end": "e1"}])
    assert len(res) == 1

def test_V2_049_BB_10_list_len_2(monkeypatch):
    field = _make_field_bva(monkeypatch, required=True)
    res = field.clean([{"start": "s1", "end": "e1"}, {"start": "s2", "end": "e2"}])
    assert len(res) == 2

def test_V2_049_BB_11_empty_str_len_0(monkeypatch):
    field = _make_field_bva(monkeypatch, required=False)
    assert field.clean("") == []

def test_V2_049_BB_12_str_len_1_invalid_json(monkeypatch):
    field = _make_field_bva(monkeypatch, required=False)
    with pytest.raises(json.JSONDecodeError):
        field.clean("a")
