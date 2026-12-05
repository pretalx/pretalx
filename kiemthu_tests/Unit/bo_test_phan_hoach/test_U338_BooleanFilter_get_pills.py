# U338 (BooleanFilter.get_pills) — Bộ test Phân hoạch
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


def test_U338_BB_01():
    pills = _bool_filter().get_pills(True)
    assert pills[0].label == "Featured: Có"


def test_U338_BB_02():
    assert _bool_filter().get_pills(False) == [
        FilterPill(param="featured", value="false", label="Featured: No")
    ]


@pytest.mark.xfail(reason="NGHI LỖI: None bị coi là False", strict=True)
def test_U338_BB_03():
    assert _bool_filter().get_pills(None) == []
