# U338 (BooleanFilter.get_pills) — Bộ test Hộp trắng (C2)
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
    ("value", "expected_value", "expected_label"),
    (
        (True, "true", "Featured: Yes"),
        (False, "false", "Featured: No"),
    ),
)
def test_boolean_filter_get_pills_maps_bool_to_choice_pill(
    value, expected_value, expected_label
):
    boolean_filter = BooleanFilter(
        name="featured",
        label="Featured",
        yes_label="Yes",
        no_label="No",
    )

    pills = boolean_filter.get_pills(value)

    assert len(pills) == 1
    assert pills[0].param == "featured"
    assert pills[0].value == expected_value
    assert pills[0].label == expected_label
