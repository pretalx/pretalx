# U155 (ChoiceFilter._grouped_choices) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('choices, expected', [([], []), ([('a', 'A')], [('a', 'A')])], ids=['U155-BB-04', 'U155-BB-05'])
def test_grouped_choices(choices, expected):
    assert ChoiceFilter(name="c", choices=choices)._grouped_choices() == expected
