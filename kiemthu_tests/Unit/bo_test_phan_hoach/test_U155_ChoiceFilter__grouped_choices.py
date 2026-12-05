# U155 (ChoiceFilter._grouped_choices) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('choices, expected', [([('a', 'A'), ('b', 'B')], [('a', 'A'), ('b', 'B')]), ([FilterChoice('a', 'A', group='G'), FilterChoice('b', 'B', group='G')], [('G', [('a', 'A'), ('b', 'B')])])], ids=['U155-BB-01', 'U155-BB-02'])
def test_grouped_choices(choices, expected):
    assert ChoiceFilter(name="c", choices=choices)._grouped_choices() == expected


@pytest.mark.xfail(
    reason="NGHI LỖI: nhóm trùng tên khi choices không sắp theo group", strict=True
)
def test_U155_BB_03():
    choices = [
        FilterChoice("a", "A", group="G"),
        FilterChoice("b", "B", group="H"),
        FilterChoice("c", "C", group="G"),
    ]
    grouped = ChoiceFilter(name="c", choices=choices)._grouped_choices()
    assert [group for group, _ in grouped].count("G") == 1
