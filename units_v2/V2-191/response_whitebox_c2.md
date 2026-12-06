# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-191` (`TalkSlot.id_suffix`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/schedule/models/slot.py` (dòng 220–230)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_191_TalkSlot_id_suffix.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-191-WB-01 | `START → 1 → 2 → EXIT` | L221→L222 (Đúng) |
| P2 | V2-191-WB-02 | `START → 1 → 3 → 4 → EXIT` | L221→L223 (Sai); L228→L229 (Đúng) |
| P3 | V2-191-WB-03 | `START → 1 → 3 → 5 → EXIT` | L221→L223 (Sai); L228→L230 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-191-WB-01 | P1 | `test_V2_191_C2_01_flag_false` | slot = SimpleNamespace(event=SimpleNamespace(get_feature_flag=lambda name: False), submis… | assert TalkSlot.id_suffix.func(slot) == '' | L221→L222 (Đúng) | Pass |
| V2-191-WB-02 | P2 | `test_V2_191_C2_02_flag_true_single_slot` | slot = SimpleNamespace(event=SimpleNamespace(get_feature_flag=lambda name: True), submiss…; qs = MagicMock(); qs.order_by.return_value = [slot] | assert TalkSlot.id_suffix.func(slot) == '' | L221→L223 (Sai); L228→L229 (Đúng) | Pass |
| V2-191-WB-03 | P3 | `test_V2_191_C2_03_flag_true_multiple_slots` | slot = SimpleNamespace(event=SimpleNamespace(get_feature_flag=lambda name: True), submiss…; qs = MagicMock(); qs.order_by.return_value = [object(), slot] | assert TalkSlot.id_suffix.func(slot) == '-1' | L221→L223 (Sai); L228→L230 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_191_TalkSlot_id_suffix.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_191_TalkSlot_id_suffix.py
"""V2-191 · TalkSlot.id_suffix — Bộ test Hộp trắng C2 (100% nhánh CFG)."""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.schedule.models.slot import TalkSlot


def test_V2_191_C2_01_flag_false():
    # Phủ L221->L222 (Đúng)
    slot = SimpleNamespace(
        event=SimpleNamespace(get_feature_flag=lambda name: False),
        submission_id=1,
        schedule_id=2,
    )
    assert TalkSlot.id_suffix.func(slot) == ""


def test_V2_191_C2_02_flag_true_single_slot(monkeypatch):
    # Phủ L221->L223 (Sai) và L228->L229 (Đúng)
    slot = SimpleNamespace(
        event=SimpleNamespace(get_feature_flag=lambda name: True),
        submission_id=1,
        schedule_id=2,
    )
    qs = MagicMock()
    qs.order_by.return_value = [slot]
    monkeypatch.setattr(TalkSlot.objects, "filter", lambda **kwargs: qs)
    assert TalkSlot.id_suffix.func(slot) == ""


def test_V2_191_C2_03_flag_true_multiple_slots(monkeypatch):
    # Phủ L221->L223 (Sai) và L228->L230 (Sai)
    slot = SimpleNamespace(
        event=SimpleNamespace(get_feature_flag=lambda name: True),
        submission_id=1,
        schedule_id=2,
    )
    qs = MagicMock()
    qs.order_by.return_value = [object(), slot]
    monkeypatch.setattr(TalkSlot.objects, "filter", lambda **kwargs: qs)
    assert TalkSlot.id_suffix.func(slot) == "-1"
```
