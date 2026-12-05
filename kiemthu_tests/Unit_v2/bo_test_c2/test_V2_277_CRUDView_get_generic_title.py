# V2-277 (CRUDView.get_generic_title) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.common.views.generic import CRUDView

pytestmark = pytest.mark.unit


def test_c2_branch_L501_L502_with_instance():
    view = SimpleNamespace(
        model=SimpleNamespace(_meta=SimpleNamespace(object_name="Speaker"))
    )
    assert CRUDView.get_generic_title(view, instance="Alice") == "Alice"


def test_c2_branch_L501_L503_without_instance():
    view = SimpleNamespace(
        model=SimpleNamespace(_meta=SimpleNamespace(object_name="Speaker"))
    )
    assert CRUDView.get_generic_title(view, instance=None) == "Speaker"
