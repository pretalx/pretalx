# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-197` (`CfP.copy_data_from`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/models/cfp.py` (dòng 145–161)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_197_CfP_copy_data_from.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-197-WB-01 | `START → 1 → 3 → 4 → 3 → 5 → EXIT` | L155→L159 (Sai); L159→L160 (lặp); L159→L161 (thoát vòng lặp) |
| P2 | V2-197-WB-02 | `START → 1 → 2 → 3 → 5 → EXIT` | L155→L156 (Đúng); L159→L161 (thoát vòng lặp) |
| P3 | V2-197-WB-03 | `START → 1 → 2 → 3 → 4 → 3 → 5 → EXIT` | L155→L156 (Đúng); L159→L160 (lặp); L159→L161 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-197-WB-01 | P1 | `test_c2_skip_false_loop_multiple` | target, source = _make_pair(); CfP.copy_data_from(target, source, skip_attributes=None) | assert getattr(target, attr) == getattr(source, attr); target.save.assert_called_once() | L155→L159 (Sai); L159→L160 (lặp); L159→L161 (thoát vòng lặp) | Pass |
| V2-197-WB-02 | P2 | `test_c2_skip_true_loop_zero` | target, source = _make_pair(); CfP.copy_data_from(target, source, skip_attributes=ALL_ATTRS) | assert getattr(target, attr) != getattr(source, attr); target.save.assert_called_once() | L155→L156 (Đúng); L159→L161 (thoát vòng lặp) | Pass |
| V2-197-WB-03 | P3 | `test_c2_skip_true_loop_once` | target, source = _make_pair(); CfP.copy_data_from(target, source, skip_attributes=ALL_ATTRS[:-1]) | assert target.fields == source.fields; assert target.headline == 'old_h'; target.save.assert_called_once() | L155→L156 (Đúng); L159→L160 (lặp); L159→L161 (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_197_CfP_copy_data_from.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_197_CfP_copy_data_from.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.models.cfp import CfP

ALL_ATTRS = ["headline", "text", "opening", "deadline", "settings", "fields"]


def _make_pair():
    target = SimpleNamespace(
        headline="old_h",
        text="old_t",
        opening="old_o",
        deadline="old_d",
        settings={"old": 1},
        fields={"old": 2},
        save=MagicMock(),
    )
    source = SimpleNamespace(
        headline="new_h",
        text="new_t",
        opening="new_o",
        deadline="new_d",
        settings={"new": 1},
        fields={"new": 2},
    )
    return target, source


def test_c2_skip_false_loop_multiple():
    """Phủ L155->L159 (Sai) và L159->L160 (lặp nhiều lần) + L159->L161 (thoát)."""
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=None)
    for attr in ALL_ATTRS:
        assert getattr(target, attr) == getattr(source, attr)
    target.save.assert_called_once()


def test_c2_skip_true_loop_zero():
    """Phủ L155->L156 (Đúng) và L159->L161 (vòng lặp 0 lần)."""
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=ALL_ATTRS)
    for attr in ALL_ATTRS:
        assert getattr(target, attr) != getattr(source, attr)
    target.save.assert_called_once()


def test_c2_skip_true_loop_once():
    """Phủ L155->L156 (Đúng) và L159->L160 (vòng lặp đúng 1 lần) -> L159->L161."""
    target, source = _make_pair()
    CfP.copy_data_from(target, source, skip_attributes=ALL_ATTRS[:-1])
    assert target.fields == source.fields
    assert target.headline == "old_h"
    target.save.assert_called_once()
```
