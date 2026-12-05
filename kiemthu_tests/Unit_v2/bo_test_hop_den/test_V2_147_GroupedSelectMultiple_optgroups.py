"""V2-147 (GroupedSelectMultiple.optgroups) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.choices
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): value & self.allow_multiple_selected, `value` & `self.allow_multiple_selected`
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
