# U336 (TableFilter.field) — Bộ test Phân hoạch
from unittest.mock import MagicMock
import pytest
from django.http import QueryDict
from pretalx.common.tables.filters import (
    RANGE,
    BooleanFilter,
    ChoiceFilter,
    FilterChoice,
    FilterPill,
    MultiChoiceFilter,
    TableFilter,
    TableFilterSet,
)


class _RangeFilter(TableFilter):
    control = RANGE

def _bool_filter():
    return BooleanFilter(name="featured", label="Featured", yes_label="Có")

class _InitialMulti(MultiChoiceFilter):
    def __init__(self, initial, **kwargs):
        super().__init__(**kwargs)
        self._initial = initial

    def get_initial(self):
        return self._initial

class _InitialBool(BooleanFilter):
    def get_initial(self):
        return True

def _state(initial, values=("submitted",)):
    return _InitialMulti(
        initial, name="state", choices=[(v, v.title()) for v in values]
    )

def _counted(count):
    qs = MagicMock()
    qs.count.return_value = count
    fs = TableFilterSet([], data=QueryDict())
    fs.filter(qs)
    return fs, qs


@pytest.mark.parametrize(
    "kwargs, expected",
    [
        ({"name": "state", "field": "state__in"}, "state__in"),
        ({"name": "state"}, "state"),
        ({"name": "state", "field": ""}, "state"),
    ],
    ids=["U336-BB-01", "U336-BB-02", "U336-BB-03"],
)
def test_table_filter_field(kwargs, expected):
    assert TableFilter(**kwargs).field == expected
