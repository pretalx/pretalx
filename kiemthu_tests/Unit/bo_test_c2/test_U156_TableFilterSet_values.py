# U156 (TableFilterSet.values) — Bộ test Hộp trắng (C2)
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


def test_table_filter_set_values_applies_initials_when_no_params_present():
    f_initial = _DummyFilter(name="state", initial="accepted", available=True)
    filter_set = TableFilterSet(
        filters=[f_initial],
        data=QueryDict(),
        apply_initials=True,
    )

    assert filter_set.values == {"state": "accepted"}
    assert f_initial.value == "accepted"
    assert f_initial.available_calls == 1


def test_table_filter_set_values_uses_empty_querydict_when_unavailable():
    f_unavailable = _DummyFilter(name="track", available=False)
    filter_set = TableFilterSet(
        filters=[f_unavailable],
        data=QueryDict("track=1"),
        apply_initials=False,
    )

    assert filter_set.values == {"track": ""}
    assert f_unavailable.available_calls == 1
    assert f_unavailable.parse_calls == [QueryDict()]
