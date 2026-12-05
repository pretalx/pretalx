# U337 (TableFilter.template_name) — Bộ test Hộp trắng (C2)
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
    ("control", "expected"),
    (
        (RANGE, "common/tables/controls/range.html"),
        (MULTI, "common/tables/controls/widget.html"),
    ),
)
def test_table_filter_template_name_by_control(control, expected):
    table_filter = TableFilter(name="created")
    table_filter.control = control

    assert table_filter.template_name == expected
