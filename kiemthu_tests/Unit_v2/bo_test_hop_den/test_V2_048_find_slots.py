"""V2-048 (find_slots) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): nodelist
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.common.components import ComponentNode, SlotNode, find_slots
from pretalx.common.components import SlotNode, find_slots

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_048_BB_06_nodelist_len_0():
    assert list(find_slots([])) == []

def test_V2_048_BB_07_nodelist_len_1():
    s1 = _make_slot()
    assert list(find_slots([s1])) == [s1]

def test_V2_048_BB_08_nodelist_len_2():
    s1, s2 = _make_slot(), _make_slot()
    assert list(find_slots([s1, s2])) == [s1, s2]

def test_V2_048_BB_09_child_nodelists_len_0():
    node = SimpleNamespace(child_nodelists=())
    assert list(find_slots([node])) == []

def test_V2_048_BB_10_child_nodelists_len_1():
    s1 = _make_slot()
    node = SimpleNamespace(child_nodelists=("a",), a=[s1])
    assert list(find_slots([node])) == [s1]

def test_V2_048_BB_11_child_nodelists_len_2():
    s1, s2 = _make_slot(), _make_slot()
    node = SimpleNamespace(child_nodelists=("a", "b"), a=[s1], b=[s2])
    assert list(find_slots([node])) == [s1, s2]
