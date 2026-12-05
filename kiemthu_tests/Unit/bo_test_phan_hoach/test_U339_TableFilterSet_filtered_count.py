# U339 (TableFilterSet.filtered_count) — Bộ test Phân hoạch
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


def test_U339_BB_01():
    assert TableFilterSet([], data=QueryDict()).filtered_count == 0


def test_U339_BB_02():
    fs, qs = _counted(5)
    assert fs.filtered_count == 5
    assert fs.filtered_count == 5
    qs.count.assert_called_once()
