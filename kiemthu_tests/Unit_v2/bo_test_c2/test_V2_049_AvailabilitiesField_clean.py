# V2-049 (AvailabilitiesField.clean) — Bộ test Hộp trắng (C2)
import json
from types import SimpleNamespace
import pytest
from django.forms import CharField, ValidationError
from pretalx.common.forms import fields as fields_module
from pretalx.common.forms.fields import AvailabilitiesField

pytestmark = pytest.mark.unit


def _make_field(monkeypatch, required=False):
    monkeypatch.setattr(fields_module, "Availability", lambda **kw: SimpleNamespace(**kw))
    monkeypatch.setattr(CharField, "clean", lambda self, val: val or "")
    field = AvailabilitiesField.__new__(AvailabilitiesField)
    field.event = SimpleNamespace(id=9)
    field.required = required
    field.error_messages = {"required_availability": "Required"}
    field._parse_availabilities_json = lambda v: json.loads(v)["availabilities"]
    field._validate_availability = lambda raw: None
    return field


def test_c2_str_empty_returns_empty_list(monkeypatch):
    # L644->L646 (False), L646->L648 (False), L649->L652 (True)
    field = _make_field(monkeypatch, required=False)
    assert field.clean("") == []


def test_c2_list_with_2_items(monkeypatch):
    # L644->L645 (True), L646->L647 (True), L649->L654 (False), L657->L658 (2 iters), L657->L661 (exit), L661->L667 (False)
    field = _make_field(monkeypatch, required=True)
    res = field.clean([{"start": "a", "end": "b"}, {"start": "c", "end": "d"}])
    assert len(res) == 2
    assert res[0].event_id == 9


def test_c2_dict_empty_required_raises(monkeypatch):
    # L644->L646 (False), L646->L647 (True), L649->L654 (False), L657->L661 (0 iter), L661->L662 (True)
    field = _make_field(monkeypatch, required=True)
    with pytest.raises(ValidationError) as exc:
        field.clean({"availabilities": []})
    assert exc.value.code == "required_availability"


def test_c2_str_json_empty_optional_returns_empty(monkeypatch):
    # L644->L646 (False), L646->L648 (False), L649->L654 (False), L657->L661 (0 iter), L661->L667 (False)
    field = _make_field(monkeypatch, required=False)
    assert field.clean('{"availabilities": []}') == []
