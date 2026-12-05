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
