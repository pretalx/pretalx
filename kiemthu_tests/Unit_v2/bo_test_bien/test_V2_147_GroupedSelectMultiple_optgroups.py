"""V2-147 (GroupedSelectMultiple.optgroups) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.choices` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-147 (GroupedSelectMultiple.optgroups) — Bộ test Biên & Cận biên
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


def _make_widget(choices):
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
    assert GroupedSelectMultiple.optgroups(_make_widget([]), "f", []) == []


def test_V2_147_BB_07_near_boundary_one_choice():
    groups = GroupedSelectMultiple.optgroups(
        _make_widget([(_ChoiceVal(1, "G1"), "One")]), "f", ["1"]
    )
    assert len(groups) == 1
    assert groups[0][0] == "G1" and groups[0][2] == 0
    assert groups[0][1][0]["subindex"] == 0 and groups[0][1][0]["selected"] is True


def test_V2_147_BB_08_near_boundary_two_choices_different_groups():
    choices = [(_ChoiceVal(1, "G1"), "One"), (_ChoiceVal(2, "G2"), "Two")]
    groups = GroupedSelectMultiple.optgroups(_make_widget(choices), "f", [])
    assert [(g[0], g[2]) for g in groups] == [("G1", 0), ("G2", 1)]
