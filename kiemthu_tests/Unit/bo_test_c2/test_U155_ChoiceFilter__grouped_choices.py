# U155 (ChoiceFilter._grouped_choices) — Bộ test Hộp trắng (C2)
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


def test_choice_filter_grouped_choices_handles_grouped_and_ungrouped_entries():
    choices = [
        FilterChoice(value="a", label="Alpha", group="Group 1"),
        FilterChoice(value="b", label="Beta", group="Group 1"),
        FilterChoice(value="c", label="Gamma", group=""),
        FilterChoice(value="d", label="Delta", group="Group 2"),
    ]
    choice_filter = ChoiceFilter(name="track", choices=choices)

    assert choice_filter._grouped_choices() == [
        ("Group 1", [("a", "Alpha"), ("b", "Beta")]),
        ("c", "Gamma"),
        ("Group 2", [("d", "Delta")]),
    ]
