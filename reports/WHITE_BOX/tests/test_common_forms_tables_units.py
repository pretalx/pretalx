from types import SimpleNamespace

import pytest

from pretalx.common.forms.tables import MAX_SORT_LEVELS, TablePreferencesForm

pytestmark = pytest.mark.unit


def _col(
    *,
    label="Col",
    visible=True,
    orderable=True,
    numeric=False,
    exclude_from_export=False,
    export_only=False,
):
    attrs = {"th": {"class": "numeric"}} if numeric else {}
    inner = SimpleNamespace(
        attrs=attrs,
        exclude_from_export=exclude_from_export,
        export_only=export_only,
    )
    return SimpleNamespace(
        verbose_name=label,
        visible=visible,
        orderable=orderable,
        column=inner,
    )


def _make_table(
    columns,
    *,
    exempt_columns=("actions",),
    current_ordering=(),
    default_columns=None,
    meta_fields=None,
):
    table = SimpleNamespace(
        columns=columns,
        canonical_column_names=list(columns.keys()),
        exempt_columns=set(exempt_columns),
        current_ordering=list(current_ordering),
    )
    if default_columns is not None:
        table.default_columns = default_columns
    if meta_fields is not None:
        table.Meta = SimpleNamespace(fields=meta_fields)
    return table


def test_table_preferences_form_requires_table():
    with pytest.raises(ValueError, match="No table provided"):
        TablePreferencesForm(table=None)


def test_table_preferences_form_init_with_selected_ordering_and_meta_defaults():
    columns = {
        "actions": _col(label="Actions"),
        "title": _col(label="Title", visible=True, orderable=True),
        "count": _col(label="Count", visible=False, orderable=True, numeric=True),
        "notes": _col(label="Notes", visible=True, orderable=False),
        "c1": _col(label="C1", orderable=True),
        "c2": _col(label="C2", orderable=True),
        "c3": _col(label="C3", orderable=True),
        "c4": _col(label="C4", orderable=True),
        "export_col": _col(label="Export", export_only=True),
    }
    table = _make_table(
        columns,
        meta_fields=["count", "title", "actions"],
    )

    form = TablePreferencesForm(
        table=table,
        export=False,
        selected=["count", "title"],
        ordering=["-count", "title", "notes", "c1", "c2", "c3", "c4"],
    )

    assert [c["name"] for c in form.shown_columns] == ["count", "title"]
    assert [c["name"] for c in form.hidden_columns] == [
        "notes",
        "c1",
        "c2",
        "c3",
        "c4",
    ]
    assert [c["name"] for c in form.sort_choices] == sorted(
        ["title", "count", "c1", "c2", "c3", "c4"],
        key=lambda n: columns[n].verbose_name,
    )
    assert len(form.sort_levels) == MAX_SORT_LEVELS
    assert form.sort_levels[0] == {
        "column": "count",
        "direction": "desc",
        "numeric": True,
    }
    assert form.sort_levels[1] == {
        "column": "title",
        "direction": "asc",
        "numeric": False,
    }
    assert form.default_columns == ["count", "title"]


def test_table_preferences_form_init_without_selected_or_ordering_falls_back():
    columns = {
        "title": _col(label="Title", visible=True, orderable=True),
        "hidden_col": _col(label="Hidden", visible=False, orderable=False),
    }
    table = _make_table(
        columns,
        current_ordering=[
            {"column": "title", "direction": "asc"},
            {"column": "hidden_col", "direction": "desc"},
        ],
    )

    form = TablePreferencesForm(table=table, selected=None, ordering=None)

    assert [c["name"] for c in form.shown_columns] == ["title"]
    assert [c["name"] for c in form.hidden_columns] == ["hidden_col"]
    assert form.sort_levels == [
        {"column": "title", "direction": "asc", "numeric": False}
    ]
    assert form.default_columns == ["title"]


def test_table_preferences_form_is_configurable_branches():
    columns = {
        "actions": _col(),
        "code": _col(),
        "internal": _col(exclude_from_export=True),
        "export_only": _col(export_only=True),
        "normal": _col(),
    }
    table = _make_table(columns)

    regular_form = TablePreferencesForm(table=table, export=False)
    assert regular_form._is_configurable("actions", columns["actions"]) is False
    assert regular_form._is_configurable("export_only", columns["export_only"]) is False
    assert regular_form._is_configurable("code", columns["code"]) is True
    assert regular_form._is_configurable("internal", columns["internal"]) is True
    assert regular_form._is_configurable("normal", columns["normal"]) is True

    export_form = TablePreferencesForm(table=table, export=True)
    assert export_form._is_configurable("actions", columns["actions"]) is False
    assert export_form._is_configurable("internal", columns["internal"]) is False
    assert export_form._is_configurable("code", columns["code"]) is False
    assert export_form._is_configurable("export_only", columns["export_only"]) is True
    assert export_form._is_configurable("normal", columns["normal"]) is True
