# U336 (TableFilter.field) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.http import QueryDict
from pretalx.common.tables.filters import (
    MULTI,
    RANGE,
    BooleanFilter,
    ChoiceFilter,
    FilterChoice,
    TableFilter,
    TableFilterSet,
)


pytestmark = pytest.mark.unit

class _DummyFilter(TableFilter):
    def __init__(self, *, available=True, initial=None, parsed=None, **kwargs):
        super().__init__(**kwargs)
        self._available = available
        self._initial = initial
        self._parsed = parsed
        self.available_calls = 0
        self.parse_calls = []

    def get_initial(self):
        return self._initial

    def is_available(self):
        self.available_calls += 1
        return self._available

    def parse(self, data):
        self.parse_calls.append(data)
        if self._parsed is not None:
            return self._parsed
        return data.get(self.param, "")


@pytest.mark.parametrize(
    ("field", "expected"),
    (
        ("custom_field", "custom_field"),
        (None, "status"),
        ("", "status"),
    ),
)
def test_table_filter_field_prefers_explicit_field_then_name(field, expected):
    table_filter = TableFilter(name="status", field=field)

    assert table_filter.field == expected
