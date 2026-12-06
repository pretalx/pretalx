# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-147` (`GroupedSelectMultiple.optgroups`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 360–391)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_147_GroupedSelectMultiple_optgroups.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-147-WB-01 | `START → 1 → 2 → 6 → EXIT` | L366→L391 (thoát vòng lặp) |
| P2 | V2-147-WB-02 | `START → 1 → 2 → 3 → 4 → 5 → 2 → 6 → EXIT ; START → 1 → 2 → 3 → 5 → 2 → 6 → EXIT` | L366→L367 (lặp); L366→L391 (thoát vòng lặp); L370→L371 (Đúng); L370→L376 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-147-WB-01 | P1 | `test_c2_loop_zero_iterations` | Gọi `test_c2_loop_zero_iterations` | assert GroupedSelectMultiple.optgroups(_make_widget([]), 'f', []) == [] | L366→L391 (thoát vòng lặp) | Pass |
| V2-147-WB-02 | P2 | `test_c2_loop_same_group_and_new_group` | choices = [(_ChoiceVal(1, 'G1'), 'A'), (_ChoiceVal(2, 'G1'), 'B'), (_ChoiceVal(3, 'G2'), …; groups = GroupedSelectMultiple.optgroups(_make_widget(choices, allow_multiple=False), 'f'… | assert len(groups) == 2; assert groups[0][0] == 'G1' and len(groups[0][1]) == 2; assert groups[0][1][0]['selected'] is True (+2 assert) | L366→L367 (lặp); L366→L391 (thoát vòng lặp); L370→L371 (Đúng); L370→L376 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_147_GroupedSelectMultiple_optgroups.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_147_GroupedSelectMultiple_optgroups.py
# V2-147 (GroupedSelectMultiple.optgroups) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import GroupedSelectMultiple

pytestmark = pytest.mark.unit


class _ChoiceVal:
    def __init__(self, val, group):
        self._val = str(val)
        self.instance = SimpleNamespace(group=group)

    def __str__(self):
        return self._val


def _make_widget(choices, allow_multiple=True):
    return SimpleNamespace(
        choices=choices,
        group_by=lambda inst: (inst.group,) if inst.group is not None else None,
        allow_multiple_selected=allow_multiple,
        create_option=lambda name, val, label, selected, index, subindex=None, attrs=None: {
            "value": str(val),
            "label": label,
            "selected": selected,
            "index": index,
            "subindex": subindex,
        },
    )


def test_c2_loop_zero_iterations():
    # L366->L391 (thoát vòng lặp 0 lần)
    assert GroupedSelectMultiple.optgroups(_make_widget([]), "f", []) == []


def test_c2_loop_same_group_and_new_group():
    # L366->L367 (lặp nhiều lần), L370->L371 (Đúng: nhóm mới), L370->L376 (Sai: cùng nhóm)
    choices = [
        (_ChoiceVal(1, "G1"), "A"),
        (_ChoiceVal(2, "G1"), "B"),
        (_ChoiceVal(3, "G2"), "C"),
    ]
    groups = GroupedSelectMultiple.optgroups(_make_widget(choices, allow_multiple=False), "f", ["1", "2"])
    assert len(groups) == 2
    assert groups[0][0] == "G1" and len(groups[0][1]) == 2
    assert groups[0][1][0]["selected"] is True
    assert groups[0][1][1]["selected"] is False
    assert groups[1][0] == "G2" and len(groups[1][1]) == 1
```
