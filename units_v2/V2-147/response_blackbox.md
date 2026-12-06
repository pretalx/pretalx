# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-147` (`GroupedSelectMultiple.optgroups`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/forms/widgets.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_147_GroupedSelectMultiple_optgroups.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách lựa chọn (self.choices) | Số lượng phần tử (bước nhảy 1) | 3 lựa chọn | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Hàm gom nhóm (self.group_by), Tập giá trị đang chọn (value), Cờ cho phép chọn nhiều (self.allow_multiple_selected).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách lựa chọn (self.choices) | P1: rỗng [] → trả về []; P2: có choice_value=None → option_value="", group=None; P3: choice_value không có .instance → group=None; P4: choice_value có .instance | Không áp dụng |
| Hàm gom nhóm (self.group_by) | P1: trả về tuple tên nhóm (cùng hoặc khác nhóm); P2: trả về None | Không áp dụng |
| Tập giá trị đang chọn (value) | P1: không có mục nào khớp → mọi selected=False; P2: có một hoặc nhiều mục khớp | Không áp dụng |
| Cờ cho phép chọn nhiều (self.allow_multiple_selected) | P1: True → mọi mục khớp đều selected=True; P2: False → chỉ mục khớp đầu tiên selected=True | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-147-BB-01` | Phân hoạch | choices: P1 (rỗng) | self.choices = [] | optgroups("tracks", []) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-02` | Phân hoạch | choices: P2 (choice_value=None) và P3 (không có .instance) | choices=[(None, "---"), ("1", "Plain")], value=[""] | optgroups("tracks", [""]) | 1 nhóm (None, [opt0, opt1], 0): opt0 có value="", selected=True, subindex=0; opt1 có value="1", selected=False, subindex=1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-03` | Phân hoạch | choices: P4; group_by: P1; value: P2; allow_multiple_selected: P1 (True) | 3 lựa chọn: A1 ("G1"), A2 ("G1"), B1 ("G2"); value=["1", "2", "3"], allow_multiple_selected=True | optgroups("tracks", ["1", "2", "3"], attrs={"class": "x"}) | 2 nhóm: ("G1", [optA1, optA2], 0) và ("G2", [optB1], 1); cả 3 đều selected=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-04` | Phân hoạch | choices: P4; group_by: P1; value: P2; allow_multiple_selected: P2 (False) | 2 lựa chọn cùng nhóm "G1" có giá trị "1", "2"; value=["1", "2"], allow_multiple_selected=False | optgroups("tracks", ["1", "2"]) | 1 nhóm ("G1", [opt1, opt2], 0): opt1.selected is True, opt2.selected is False | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-05` | Phân hoạch | choices: P4; group_by: P2 (None); value: P1 (không khớp) | 1 lựa chọn có .instance nhưng group_by trả về None; value=["99"] | optgroups("tracks", ["99"]) | 1 nhóm (None, [opt], 0) với selected=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-06` | Biên | len(choices) = 0 (min, vòng lặp 0 lần) | self.choices = [] | optgroups("f", []) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-07` | Cận biên | len(choices) = 1 (min+1, vòng lặp 1 lần) | 1 lựa chọn thuộc nhóm "G1" | optgroups("f", ["1"]) | Trả về 1 nhóm ("G1", [opt0], 0) với subindex=0, selected=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-147-BB-08` | Cận biên | len(choices) = 2 (min+2, 2 lựa chọn khác nhóm) | 2 lựa chọn khác nhóm "G1" và "G2" | optgroups("f", []) | Trả về 2 nhóm với group_index là 0 và 1 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_147_GroupedSelectMultiple_optgroups.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_147_GroupedSelectMultiple_optgroups.py
"""V2-147 (GroupedSelectMultiple.optgroups) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.choices
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.group_by, value, self.allow_multiple_selected
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import GroupedSelectMultiple

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

class _ChoiceVal:
    def __init__(self, val, instance=None):
        self._val = str(val)
        self.instance = instance

    def __str__(self):
        return self._val

def _make_widget(choices, group_by=lambda inst: (inst.group,), allow_multiple=True):
    return SimpleNamespace(
        choices=choices,
        group_by=group_by,
        allow_multiple_selected=allow_multiple,
        create_option=lambda name, val, label, selected, index, subindex=None, attrs=None: {
            "name": name,
            "value": str(val),
            "label": label,
            "selected": selected,
            "index": index,
            "subindex": subindex,
            "attrs": attrs,
        },
    )

def test_V2_147_BB_01_empty_choices():
    w = _make_widget([])
    assert GroupedSelectMultiple.optgroups(w, "tracks", []) == []

def test_V2_147_BB_02_none_and_plain_choices():
    w = _make_widget([(None, "---"), ("1", "Plain")])
    groups = GroupedSelectMultiple.optgroups(w, "tracks", [""])
    assert len(groups) == 1
    name, opts, idx = groups[0]
    assert name is None
    assert idx == 0
    assert opts[0]["value"] == "" and opts[0]["selected"] is True and opts[0]["subindex"] == 0
    assert opts[1]["value"] == "1" and opts[1]["selected"] is False and opts[1]["subindex"] == 1

def test_V2_147_BB_03_grouped_multiple_selected():
    choices = [
        (_ChoiceVal(1, SimpleNamespace(group="G1")), "A1"),
        (_ChoiceVal(2, SimpleNamespace(group="G1")), "A2"),
        (_ChoiceVal(3, SimpleNamespace(group="G2")), "B1"),
    ]
    w = _make_widget(choices, allow_multiple=True)
    groups = GroupedSelectMultiple.optgroups(w, "tracks", ["1", "2", "3"], attrs={"class": "x"})
    assert len(groups) == 2
    assert groups[0][0] == "G1" and groups[0][2] == 0
    assert [o["subindex"] for o in groups[0][1]] == [0, 1]
    assert all(o["selected"] is True for o in groups[0][1])
    assert groups[1][0] == "G2" and groups[1][2] == 1
    assert groups[1][1][0]["selected"] is True and groups[1][1][0]["attrs"] == {"class": "x"}

def test_V2_147_BB_04_single_select_only_first_selected():
    choices = [
        (_ChoiceVal(1, SimpleNamespace(group="G1")), "A1"),
        (_ChoiceVal(2, SimpleNamespace(group="G1")), "A2"),
    ]
    w = _make_widget(choices, allow_multiple=False)
    groups = GroupedSelectMultiple.optgroups(w, "tracks", ["1", "2"])
    assert len(groups) == 1
    assert groups[0][1][0]["selected"] is True
    assert groups[0][1][1]["selected"] is False

def test_V2_147_BB_05_group_by_returns_none_and_unselected():
    choices = [(_ChoiceVal(1, SimpleNamespace(group=None)), "A1")]
    w = _make_widget(choices, group_by=lambda inst: None)
    groups = GroupedSelectMultiple.optgroups(w, "tracks", ["99"])
    assert len(groups) == 1
    assert groups[0][0] is None
    assert groups[0][1][0]["selected"] is False

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

class _ChoiceVal_bva:
    def __init__(self, val, group):
        self._val = str(val)
        self.instance = SimpleNamespace(group=group)

    def __str__(self):
        return self._val

def _make_widget_bva(choices):
    return SimpleNamespace(
        choices=choices,
        group_by=lambda inst: (inst.group,),
        allow_multiple_selected=True,
        create_option=lambda name, val, label, selected, index, subindex=None, attrs=None: {
            "value": str(val),
            "selected": selected,
            "index": index,
            "subindex": subindex,
        },
    )

def test_V2_147_BB_06_boundary_zero_choices():
    assert GroupedSelectMultiple.optgroups(_make_widget_bva([]), "f", []) == []

def test_V2_147_BB_07_near_boundary_one_choice():
    groups = GroupedSelectMultiple.optgroups(
        _make_widget_bva([(_ChoiceVal_bva(1, "G1"), "One")]), "f", ["1"]
    )
    assert len(groups) == 1
    assert groups[0][0] == "G1" and groups[0][2] == 0
    assert groups[0][1][0]["subindex"] == 0 and groups[0][1][0]["selected"] is True

def test_V2_147_BB_08_near_boundary_two_choices_different_groups():
    choices = [(_ChoiceVal_bva(1, "G1"), "One"), (_ChoiceVal_bva(2, "G2"), "Two")]
    groups = GroupedSelectMultiple.optgroups(_make_widget_bva(choices), "f", [])
    assert [(g[0], g[2]) for g in groups] == [("G1", 0), ("G2", 1)]
```
