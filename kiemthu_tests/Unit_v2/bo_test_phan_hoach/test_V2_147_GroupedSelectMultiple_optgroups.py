"""V2-147 (GroupedSelectMultiple.optgroups) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.choices`, `value` & `self.allow_multiple_selected` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-147 (GroupedSelectMultiple.optgroups) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import GroupedSelectMultiple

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
