# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-069` (`V1SubmitterAccessCodeSerializer.update`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/serializers/access_code.py` (dòng 132–144)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_069_V1SubmitterAccessCodeSerializer_update.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-069-WB-01 | `START → 1 → 2 → 5 → 6 → 9 → EXIT` | L136→L137 (Đúng); L140→L141 (Đúng) |
| P2 | V2-069-WB-02 | `START → 1 → 3 → 4 → 5 → 7 → 8 → 9 → EXIT` | L136→L138 (Sai); L138→L139 (Đúng); L140→L142 (Sai); L142→L143 (Đúng) |
| P3 | V2-069-WB-03 | `START → 1 → 3 → 5 → 7 → 9 → EXIT` | L136→L138 (Sai); L138→L140 (Sai); L140→L142 (Sai); L142→L144 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-069-WB-01 | P1 | `test_c2_set_track_and_set_submission_type` | t1, st1 = (object(), object()); ser, instance = _setup(monkeypatch, initial_data={}); res = ser.update(instance, {'track': t1, 'submission_type': st1}) | assert res is instance; instance.tracks.set.assert_called_once_with([t1]); instance.submission_types.set.assert_called_once_with([st1]) | L136→L137 (Đúng); L140→L141 (Đúng) | Pass |
| V2-069-WB-02 | P2 | `test_c2_clear_track_and_clear_submission_type` | ser, instance = _setup(monkeypatch, initial_data={'track': None, 'submission_type': None}); res = ser.update(instance, {}) | assert res is instance; instance.tracks.clear.assert_called_once_with(); instance.submission_types.clear.assert_called_once_with() | L136→L138 (Sai); L138→L139 (Đúng); L140→L142 (Sai); L142→L143 (Đúng) | Pass |
| V2-069-WB-03 | P3 | `test_c2_skip_both_when_absent_from_initial_data` | ser, instance = _setup(monkeypatch, initial_data={}); res = ser.update(instance, {}) | assert res is instance; instance.tracks.set.assert_not_called(); instance.tracks.clear.assert_not_called() (+2 assert) | L136→L138 (Sai); L138→L140 (Sai); L140→L142 (Sai); L142→L144 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_069_V1SubmitterAccessCodeSerializer_update.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_069_V1SubmitterAccessCodeSerializer_update.py
# V2-069 (V1SubmitterAccessCodeSerializer.update) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.api.serializers.access_code import V1SubmitterAccessCodeSerializer
from pretalx.api.serializers.mixins import PretalxSerializer

pytestmark = pytest.mark.unit


def _setup(monkeypatch, *, initial_data):
    monkeypatch.setattr(
        PretalxSerializer,
        "update",
        lambda self, instance, validated_data: instance,
        raising=False,
    )
    ser = object.__new__(V1SubmitterAccessCodeSerializer)
    ser.initial_data = initial_data
    instance = SimpleNamespace(
        tracks=SimpleNamespace(set=MagicMock(), clear=MagicMock()),
        submission_types=SimpleNamespace(set=MagicMock(), clear=MagicMock()),
    )
    return ser, instance


def test_c2_set_track_and_set_submission_type(monkeypatch):
    # L136->L137 (T), L140->L141 (T)
    t1, st1 = object(), object()
    ser, instance = _setup(monkeypatch, initial_data={})

    res = ser.update(instance, {"track": t1, "submission_type": st1})

    assert res is instance
    instance.tracks.set.assert_called_once_with([t1])
    instance.submission_types.set.assert_called_once_with([st1])


def test_c2_clear_track_and_clear_submission_type(monkeypatch):
    # L136->L138 (F), L138->L139 (T), L140->L142 (F), L142->L143 (T)
    ser, instance = _setup(
        monkeypatch, initial_data={"track": None, "submission_type": None}
    )

    res = ser.update(instance, {})

    assert res is instance
    instance.tracks.clear.assert_called_once_with()
    instance.submission_types.clear.assert_called_once_with()


def test_c2_skip_both_when_absent_from_initial_data(monkeypatch):
    # L136->L138 (F), L138->L140 (F), L140->L142 (F), L142->L144 (F)
    ser, instance = _setup(monkeypatch, initial_data={})

    res = ser.update(instance, {})

    assert res is instance
    instance.tracks.set.assert_not_called()
    instance.tracks.clear.assert_not_called()
    instance.submission_types.set.assert_not_called()
    instance.submission_types.clear.assert_not_called()
```
