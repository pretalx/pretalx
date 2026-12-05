# U156 (TableFilterSet.values) — Bộ test Phân hoạch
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


def test_U156_BB_01():
    fs = TableFilterSet([_state(["submitted"])], data=QueryDict())
    assert fs.values == {"state": ["submitted"]}
    assert fs.data.getlist("state") == ["submitted"]


def test_U156_BB_02():
    table_filter = _state(["submitted"], ("submitted", "accepted"))
    fs = TableFilterSet([table_filter], data=QueryDict("state=accepted"))
    first = fs.values
    fs.data = QueryDict("state=submitted")
    assert first == {"state": ["accepted"]}
    assert table_filter.value == ["accepted"]
    assert fs.values is first


def test_U156_BB_03():
    fs = TableFilterSet(
        [_state(["submitted"], ("submitted", "accepted"))],
        data=QueryDict(),
        apply_initials=False,
    )
    assert fs.values == {"state": []}


@pytest.mark.xfail(
    reason="NGHI LỖI: _apply_initials ghi str(True)='True', BooleanFilter.parse không nhận -> None",
    strict=True,
)
def test_U156_BB_04():
    fs = TableFilterSet([_InitialBool(name="featured")], data=QueryDict())
    assert fs.values["featured"] is True


def test_U156_BB_05():
    fs = TableFilterSet([_state(None)], data=QueryDict(), apply_initials=True)
    assert fs.values == {"state": []}


def test_U156_BB_06():
    track = ChoiceFilter(name="track", choices=[("1", "One")], min_choices=2)
    fs = TableFilterSet([track], data=QueryDict("track=1"))
    assert fs.values["track"] == ""
