"""V2-048 (find_slots) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `nodelist` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-048 (find_slots) — Bộ test Hộp đen: Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common.components import ComponentNode, SlotNode, find_slots

pytestmark = pytest.mark.unit


def _make_slot():
    return SlotNode.__new__(SlotNode)


def _make_component(children=()):
    comp = ComponentNode.__new__(ComponentNode)
    comp.child_nodelists = ("nodelist",)
    comp.nodelist = list(children)
    return comp


def test_V2_048_BB_01_empty_nodelist():
    assert list(find_slots([])) == []


def test_V2_048_BB_02_direct_slot_node():
    s1 = _make_slot()
    assert list(find_slots([s1])) == [s1]


def test_V2_048_BB_03_nested_component_node_ignored():
    inner = _make_slot()
    comp = _make_component([inner])
    assert list(find_slots([comp])) == []


def test_V2_048_BB_04_regular_node_recurses_into_child_nodelist():
    s_nested = _make_slot()
    wrapper = SimpleNamespace(child_nodelists=("nodelist_true",), nodelist_true=[s_nested])
    assert list(find_slots([wrapper])) == [s_nested]


def test_V2_048_BB_05_regular_node_missing_or_empty_children():
    wrapper = SimpleNamespace(child_nodelists=("missing", "empty"), empty=[])
    assert list(find_slots([wrapper])) == []
