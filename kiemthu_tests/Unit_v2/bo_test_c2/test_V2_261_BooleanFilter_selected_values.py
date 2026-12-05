# V2-261 (BooleanFilter.selected_values) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.tables.filters import BooleanFilter, EMPTY_VALUE


pytestmark = pytest.mark.unit


def test_V2_261_c2_value_is_none():
    assert BooleanFilter.selected_values(SimpleNamespace(), None) == [EMPTY_VALUE]


def test_V2_261_c2_value_not_none_true_and_false():
    fake = SimpleNamespace()
    assert BooleanFilter.selected_values(fake, True) == ["true"]
    assert BooleanFilter.selected_values(fake, False) == ["false"]
