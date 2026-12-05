# V2-262 (TableFilterSet.is_set) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.tables.filters import TableFilterSet


pytestmark = pytest.mark.unit


def test_V2_262_c2_missing_filter():
    fs = SimpleNamespace(filters={}, values={})
    assert TableFilterSet.is_set(fs, "missing") is False


def test_V2_262_c2_existing_filter_all_boolean_outcomes():
    f_set = SimpleNamespace(
        has_value=lambda v: v is not None,
        is_default=lambda v: v == "default",
    )
    fs = SimpleNamespace(
        filters={"a": f_set, "b": f_set, "c": f_set},
        values={"a": "custom", "b": "default", "c": None},
    )
    assert TableFilterSet.is_set(fs, "a") is True
    assert TableFilterSet.is_set(fs, "b") is False
    assert TableFilterSet.is_set(fs, "c") is False
