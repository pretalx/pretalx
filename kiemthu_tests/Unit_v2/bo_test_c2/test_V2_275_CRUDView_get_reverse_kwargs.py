# V2-275 (CRUDView.get_reverse_kwargs) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.common.views.generic import CRUDView

pytestmark = pytest.mark.unit


def test_c2_branch_L490_L491_with_instance():
    view = SimpleNamespace(lookup_field="pk")
    instance = SimpleNamespace(pk=99)
    assert CRUDView.get_reverse_kwargs(view, "update", instance=instance) == {"pk": 99}


def test_c2_branch_L490_L492_without_instance():
    view = SimpleNamespace(lookup_field="pk")
    assert CRUDView.get_reverse_kwargs(view, "list", instance=None) == {}
