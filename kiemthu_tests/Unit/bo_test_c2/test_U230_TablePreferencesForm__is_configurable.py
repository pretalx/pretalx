# U230 (TablePreferencesForm._is_configurable) — Bộ test Hộp trắng (C2)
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
