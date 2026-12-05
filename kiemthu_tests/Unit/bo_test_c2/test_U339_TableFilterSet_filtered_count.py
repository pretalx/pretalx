# U339 (TableFilterSet.filtered_count) — Bộ test Hộp trắng (C2)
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


def test_table_filter_set_filtered_count_returns_zero_when_none():
    filter_set = TableFilterSet(filters=[])

    assert filter_set.filtered_count == 0


def test_table_filter_set_filtered_count_delegates_to_queryset_count():
    filter_set = TableFilterSet(filters=[])
    filter_set._filtered_qs = SimpleNamespace(count=lambda: 7)

    assert filter_set.filtered_count == 7
