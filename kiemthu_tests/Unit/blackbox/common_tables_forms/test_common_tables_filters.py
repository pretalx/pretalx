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


# ---------- U336: TableFilter.field ----------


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


# ---------- U337: TableFilter.template_name ----------


class _RangeFilter(TableFilter):
    control = RANGE


@pytest.mark.parametrize(
    "cls, expected",
    [
        (_RangeFilter, "common/tables/controls/range.html"),
        (TableFilter, "common/tables/controls/widget.html"),
    ],
    ids=["U337-BB-01", "U337-BB-02"],
)
def test_table_filter_template_name(cls, expected):
    assert cls(name="x").template_name == expected


# ---------- U155: ChoiceFilter._grouped_choices ----------


@pytest.mark.parametrize(
    "choices, expected",
    [
        ([("a", "A"), ("b", "B")], [("a", "A"), ("b", "B")]),
        (
            [FilterChoice("a", "A", group="G"), FilterChoice("b", "B", group="G")],
            [("G", [("a", "A"), ("b", "B")])],
        ),
        ([], []),
        ([("a", "A")], [("a", "A")]),
    ],
    ids=["U155-BB-01", "U155-BB-02", "U155-BB-04", "U155-BB-05"],
)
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


# ---------- U338: BooleanFilter.get_pills ----------


def _bool_filter():
    return BooleanFilter(name="featured", label="Featured", yes_label="Có")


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


# ---------- U156: TableFilterSet.values ----------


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


# ---------- U339: TableFilterSet.filtered_count ----------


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


@pytest.mark.parametrize("count", [0, 1], ids=["U339-BB-03", "U339-BB-04"])
def test_filtered_count(count):
    fs, _ = _counted(count)
    assert fs.filtered_count == count
