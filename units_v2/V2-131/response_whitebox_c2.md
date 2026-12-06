# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-131` (`V1SubmitterAccessCodeSerializer.to_representation`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/serializers/access_code.py` (dòng 97–120)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_131_V1SubmitterAccessCodeSerializer_to_representation.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 10`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-131-WB-01 | `START → 1 → 2 → 4 → 5 → 7 → EXIT` | L108→L109 (Đúng); L113→L114 (Đúng) |
| P2 | V2-131-WB-02 | `START → 1 → 3 → 4 → 6 → 7 → EXIT` | L108→L111 (Sai); L113→L118 (Sai) |
| P3 | V2-131-WB-03 | `START → 1 → 3 → 4 → 6 → 7 → EXIT` | L108→L111 (Sai); L113→L118 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-131-WB-01 | P1 | `test_V2_131_C2_both_true` | s = _make_serializer(monkeypatch, request=SimpleNamespace()); inst = SimpleNamespace(tracks=_make_rel(SimpleNamespace(pk=1)), submission_types=_make_re…; data = s.to_representation(inst) | assert data == {'track': {'expanded': 'track'}, 'submission_type': {'expanded': 'st'}} | L108→L109 (Đúng); L113→L114 (Đúng) | Pass |
| V2-131-WB-02 | P2 | `test_V2_131_C2_both_false_with_objects` | s = _make_serializer(monkeypatch, request=SimpleNamespace()); inst = SimpleNamespace(tracks=_make_rel(SimpleNamespace(pk=1)), submission_types=_make_re…; data = s.to_representation(inst) | assert data == {'track': 1, 'submission_type': 2} | L108→L111 (Sai); L113→L118 (Sai) | Pass |
| V2-131-WB-03 | P3 | `test_V2_131_C2_both_false_with_none` | s = _make_serializer(monkeypatch, request=None); inst = SimpleNamespace(tracks=_make_rel(None), submission_types=_make_rel(None)); data = s.to_representation(inst) | assert data == {'track': None, 'submission_type': None} | L108→L111 (Sai); L113→L118 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_131_V1SubmitterAccessCodeSerializer_to_representation.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_131_V1SubmitterAccessCodeSerializer_to_representation.py
from types import SimpleNamespace
from unittest.mock import MagicMock

import pretalx.api.serializers.access_code as ac_module
from pretalx.api.serializers.access_code import V1SubmitterAccessCodeSerializer
from pretalx.api.serializers.mixins import PretalxSerializer


def _make_rel(first_obj):
    return SimpleNamespace(order_by=lambda *args: SimpleNamespace(first=lambda: first_obj))


def _make_serializer(monkeypatch, request):
    monkeypatch.setattr(PretalxSerializer, "to_representation", lambda self, inst: {})
    s = V1SubmitterAccessCodeSerializer.__new__(V1SubmitterAccessCodeSerializer)
    s.parent = None
    s._context = {"request": request}
    s._track_serializer = SimpleNamespace(
        to_representation=MagicMock(return_value={"expanded": "track"})
    )
    s._submission_type_serializer = SimpleNamespace(
        to_representation=MagicMock(return_value={"expanded": "st"})
    )
    return s


def test_V2_131_C2_both_true(monkeypatch):
    """Phủ nhánh L108->L109 (Đúng) và L113->L114 (Đúng)."""
    monkeypatch.setattr(ac_module, "is_expanded", lambda req, field: True)
    s = _make_serializer(monkeypatch, request=SimpleNamespace())
    inst = SimpleNamespace(
        tracks=_make_rel(SimpleNamespace(pk=1)),
        submission_types=_make_rel(SimpleNamespace(pk=2)),
    )
    data = s.to_representation(inst)
    assert data == {"track": {"expanded": "track"}, "submission_type": {"expanded": "st"}}


def test_V2_131_C2_both_false_with_objects(monkeypatch):
    """Phủ nhánh L108->L111 (Sai, có track) và L113->L118 (Sai, có submission_type)."""
    monkeypatch.setattr(ac_module, "is_expanded", lambda req, field: False)
    s = _make_serializer(monkeypatch, request=SimpleNamespace())
    inst = SimpleNamespace(
        tracks=_make_rel(SimpleNamespace(pk=1)),
        submission_types=_make_rel(SimpleNamespace(pk=2)),
    )
    data = s.to_representation(inst)
    assert data == {"track": 1, "submission_type": 2}


def test_V2_131_C2_both_false_with_none(monkeypatch):
    """Phủ nhánh L108->L111 (Sai, track=None) và L113->L118 (Sai, submission_type=None)."""
    monkeypatch.setattr(ac_module, "is_expanded", lambda req, field: True)
    s = _make_serializer(monkeypatch, request=None)
    inst = SimpleNamespace(tracks=_make_rel(None), submission_types=_make_rel(None))
    data = s.to_representation(inst)
    assert data == {"track": None, "submission_type": None}
```
