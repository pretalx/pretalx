# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-049` (`AvailabilitiesField.clean`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/forms/fields.py` (dòng 643–667)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_049_AvailabilitiesField_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 18`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-049-WB-01 | `START → 1 → 3 → 5 → 6 → EXIT` | L644→L646 (Sai); L646→L648 (Sai); L649→L652 (Đúng) |
| P2 | V2-049-WB-02 | `START → 1 → 2 → 3 → 4 → 5 → 7 → 8 → 9 → 8 → 10 → 12 → EXIT` | L644→L645 (Đúng); L646→L647 (Đúng); L649→L654 (Sai); L657→L658 (lặp); L657→L661 (thoát vòng lặp); L661→L667 (Sai) |
| P3 | V2-049-WB-03 | `START → 1 → 3 → 4 → 5 → 7 → 8 → 10 → 11 → EXIT` | L644→L646 (Sai); L646→L647 (Đúng); L649→L654 (Sai); L657→L661 (thoát vòng lặp); L661→L662 (Đúng) |
| P4 | V2-049-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → 10 → 12 → EXIT` | L644→L646 (Sai); L646→L648 (Sai); L649→L654 (Sai); L657→L661 (thoát vòng lặp); L661→L667 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-049-WB-01 | P1 | `test_c2_str_empty_returns_empty_list` | field = _make_field(monkeypatch, required=False) | assert field.clean('') == [] | L644→L646 (Sai); L646→L648 (Sai); L649→L652 (Đúng) | Pass |
| V2-049-WB-02 | P2 | `test_c2_list_with_2_items` | field = _make_field(monkeypatch, required=True); res = field.clean([{'start': 'a', 'end': 'b'}, {'start': 'c', 'end': 'd'}]) | assert len(res) == 2; assert res[0].event_id == 9 | L644→L645 (Đúng); L646→L647 (Đúng); L649→L654 (Sai); L657→L658 (lặp); L657→L661 (thoát vòng lặp); L661→L667 (Sai) | Pass |
| V2-049-WB-03 | P3 | `test_c2_dict_empty_required_raises` | field = _make_field(monkeypatch, required=True); field.clean({'availabilities': []}) | Ném ngoại lệ (pytest.raises(ValidationError)); assert exc.value.code == 'required_availability' | L644→L646 (Sai); L646→L647 (Đúng); L649→L654 (Sai); L657→L661 (thoát vòng lặp); L661→L662 (Đúng) | Pass |
| V2-049-WB-04 | P4 | `test_c2_str_json_empty_optional_returns_empty` | field = _make_field(monkeypatch, required=False) | assert field.clean('{"availabilities": []}') == [] | L644→L646 (Sai); L646→L648 (Sai); L649→L654 (Sai); L657→L661 (thoát vòng lặp); L661→L667 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_049_AvailabilitiesField_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_049_AvailabilitiesField_clean.py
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
```
