# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-138` (`BaseCfPStep.get_prev_applicable`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 65–70)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_138_BaseCfPStep_get_prev_applicable.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-138-WB-01 | `START → 1 → EXIT` | L67→thoát hàm (Sai) |
| P2 | V2-138-WB-02 | `START → 1 → 2 → 3 → EXIT` | L67→L68 (Đúng); L68→L69 (Đúng) |
| P3 | V2-138-WB-03 | `START → 1 → 2 → 4 → EXIT` | L67→L68 (Đúng); L68→L70 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-138-WB-01 | P1 | `test_V2_138_C2_branch_L67_false_no_previous` | step = SimpleNamespace() | assert BaseCfPStep.get_prev_applicable(step, SimpleNamespace()) is None | L67→thoát hàm (Sai) | Pass |
| V2-138-WB-02 | P2 | `test_V2_138_C2_branch_L67_true_L68_true` | req = SimpleNamespace(); target = SimpleNamespace(name='earlier'); prev = SimpleNamespace(is_applicable=MagicMock(return_value=False), get_prev_applicable=M… (+1 thiết lập) | assert BaseCfPStep.get_prev_applicable(step, req) is target; prev.is_applicable.assert_called_once_with(req); prev.get_prev_applicable.assert_called_once_with(req) | L67→L68 (Đúng); L68→L69 (Đúng) | Pass |
| V2-138-WB-03 | P3 | `test_V2_138_C2_branch_L67_true_L68_false` | req = SimpleNamespace(); prev = SimpleNamespace(is_applicable=MagicMock(return_value=True), get_prev_applicable=Ma…; step = SimpleNamespace(_previous=prev) | assert BaseCfPStep.get_prev_applicable(step, req) is prev; prev.is_applicable.assert_called_once_with(req); prev.get_prev_applicable.assert_not_called() | L67→L68 (Đúng); L68→L70 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_138_BaseCfPStep_get_prev_applicable.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_138_BaseCfPStep_get_prev_applicable.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.cfp.flow.base import BaseCfPStep


def test_V2_138_C2_branch_L67_false_no_previous():
    """Phủ nhánh L67->thoát hàm (if previous_step: Sai)."""
    step = SimpleNamespace()
    assert BaseCfPStep.get_prev_applicable(step, SimpleNamespace()) is None


def test_V2_138_C2_branch_L67_true_L68_true():
    """Phủ nhánh L67->L68 (Đúng) và L68->L69 (if not previous_step.is_applicable: Đúng)."""
    req = SimpleNamespace()
    target = SimpleNamespace(name="earlier")
    prev = SimpleNamespace(
        is_applicable=MagicMock(return_value=False),
        get_prev_applicable=MagicMock(return_value=target),
    )
    step = SimpleNamespace(_previous=prev)
    assert BaseCfPStep.get_prev_applicable(step, req) is target
    prev.is_applicable.assert_called_once_with(req)
    prev.get_prev_applicable.assert_called_once_with(req)


def test_V2_138_C2_branch_L67_true_L68_false():
    """Phủ nhánh L67->L68 (Đúng) và L68->L70 (if not previous_step.is_applicable: Sai)."""
    req = SimpleNamespace()
    prev = SimpleNamespace(
        is_applicable=MagicMock(return_value=True),
        get_prev_applicable=MagicMock(),
    )
    step = SimpleNamespace(_previous=prev)
    assert BaseCfPStep.get_prev_applicable(step, req) is prev
    prev.is_applicable.assert_called_once_with(req)
    prev.get_prev_applicable.assert_not_called()
```
