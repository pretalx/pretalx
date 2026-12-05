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
    ("field", "expected"),
    (
        ("custom_field", "custom_field"),
        (None, "status"),
        ("", "status"),
    ),
)
def test_table_filter_field_prefers_explicit_field_then_name(field, expected):
    table_filter = TableFilter(name="status", field=field)

    assert table_filter.field == expected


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


def test_choice_filter_grouped_choices_empty():
    choice_filter = ChoiceFilter(name="track", choices=[])

    assert choice_filter._grouped_choices() == []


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


def test_table_filter_set_values_empty_filters():
    filter_set = TableFilterSet(filters=[], data=QueryDict())

    assert filter_set.values == {}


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


def test_table_filter_set_values_skips_initials_when_disabled_or_param_present():
    f_disabled = _DummyFilter(name="state", initial="accepted")
    filter_set_disabled = TableFilterSet(
        filters=[f_disabled],
        data=QueryDict(),
        apply_initials=False,
    )

    assert filter_set_disabled.values == {"state": ""}
    assert f_disabled.available_calls == 0

    f_present = _DummyFilter(name="state", initial="accepted")
    filter_set_present = TableFilterSet(
        filters=[f_present],
        data=QueryDict("state=submitted"),
        apply_initials=True,
    )

    assert filter_set_present.values == {"state": "submitted"}
    assert f_present.available_calls == 1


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


def test_table_filter_set_filtered_count_returns_zero_when_none():
    filter_set = TableFilterSet(filters=[])

    assert filter_set.filtered_count == 0


def test_table_filter_set_filtered_count_delegates_to_queryset_count():
    filter_set = TableFilterSet(filters=[])
    filter_set._filtered_qs = SimpleNamespace(count=lambda: 7)

    assert filter_set.filtered_count == 7
