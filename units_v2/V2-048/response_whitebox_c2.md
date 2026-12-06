# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-048` (`find_slots`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/components.py` (dòng 79–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_048_find_slots.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 13`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-048-WB-01 | `START → 1 → EXIT` | L81→thoát hàm (thoát vòng lặp) |
| P2 | V2-048-WB-02 | `START → 1 → 2 → 3 → 1 → EXIT ; START → 1 → 2 → 4 → 1 → EXIT ; START → 1 → 2 → 4 → 5 → 1 → EXIT ; START → 1 → 2 → 4 → 5 → 6 → 5 → 1 → EXIT ; START → 1 → 2 → 4 → 5 → 6 → 7 → 5 → 1 → EXIT` | L81→L82 (lặp); L81→thoát hàm (thoát vòng lặp); L82→L83 (Đúng); L82→L84 (Sai); L84→L81 (Sai); L84→L85 (Đúng); L85→L81 (thoát vòng lặp); L85→L86 (lặp); L87→L85 (Sai); L87→L88 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-048-WB-01 | P1 | `test_c2_empty_nodelist` | Gọi `test_c2_empty_nodelist` | assert list(find_slots([])) == [] | L81→thoát hàm (thoát vòng lặp) | Pass |
| V2-048-WB-02 | P2 | `test_c2_all_node_branches_and_loops` | s_top = SlotNode.__new__(SlotNode); s_child = SlotNode.__new__(SlotNode); comp = ComponentNode.__new__(ComponentNode) (+5 thiết lập) | assert result == [s_top, s_child] | L81→L82 (lặp); L81→thoát hàm (thoát vòng lặp); L82→L83 (Đúng); L82→L84 (Sai); L84→L81 (Sai); L84→L85 (Đúng); L85→L81 (thoát vòng lặp); L85→L86 (lặp); L87→L85 (Sai); L87→L88 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_048_find_slots.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_048_find_slots.py
# V2-048 (find_slots) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.components import ComponentNode, SlotNode, find_slots

pytestmark = pytest.mark.unit


def test_c2_empty_nodelist():
    # L81->exit (0 iter)
    assert list(find_slots([])) == []


def test_c2_all_node_branches_and_loops():
    # Covers:
    # L81->L82 (loop), L81->exit
    # L82->L83 (True: SlotNode), L82->L84 (False)
    # L84->L81 (False: ComponentNode), L84->L85 (True: regular node)
    # L85->L81 (0 attrs & after 2 attrs), L85->L86 (loop)
    # L87->L85 (False: None/empty child), L87->L88 (True: non-empty child -> recurse)
    s_top = SlotNode.__new__(SlotNode)
    s_child = SlotNode.__new__(SlotNode)
    comp = ComponentNode.__new__(ComponentNode)
    comp.child_nodelists = ("nodelist",)
    comp.nodelist = [SlotNode.__new__(SlotNode)]

    node_no_attrs = SimpleNamespace(child_nodelists=())
    node_with_attrs = SimpleNamespace(
        child_nodelists=("absent", "present"),
        present=[s_child],
    )

    result = list(find_slots([s_top, comp, node_no_attrs, node_with_attrs]))
    assert result == [s_top, s_child]
```
