"""V2-048 (find_slots) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `nodelist` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-048 (find_slots) — Bộ test Hộp đen: Biên & Cận biên
from types import SimpleNamespace
import pytest
from pretalx.common.components import SlotNode, find_slots

pytestmark = pytest.mark.unit


def _make_slot():
    return SlotNode.__new__(SlotNode)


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
