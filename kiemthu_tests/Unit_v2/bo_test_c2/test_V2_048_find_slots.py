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
