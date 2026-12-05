# U230 (TablePreferencesForm._is_configurable) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common.forms.tables import TablePreferencesForm


def _col(label, visible=True, orderable=True, **inner):
    inner.setdefault("attrs", {})
    return SimpleNamespace(
        verbose_name=label,
        visible=visible,
        orderable=orderable,
        column=SimpleNamespace(**inner),
    )

def _table(columns, canonical=None, ordering=(), default_columns=None, fields=None):
    return SimpleNamespace(
        columns=columns,
        canonical_column_names=list(canonical or columns),
        current_ordering=list(ordering),
        default_columns=default_columns,
        Meta=SimpleNamespace(fields=fields) if fields else None,
        exempt_columns=("pk", "actions"),
    )

def _base(**kwargs):
    columns = {
        "pk": _col("ID", orderable=False),
        "title": _col("Title"),
        "state": _col("State", visible=False),
        "actions": _col("", orderable=False),
    }
    return _table(columns, **kwargs)

def _six():
    return _table({n: _col(n.upper()) for n in "abcdef"})

def _names(entries):
    return [entry["name"] for entry in entries]


@pytest.mark.parametrize(
    "export, name, column, expected",
    [
        (True, "title", _col("Title"), True),
        (True, "c", _col("C", exclude_from_export=True), False),
        (True, "code", _col("ID"), False),
        (False, "notes", _col("Notes", export_only=True), False),
        (False, "code", SimpleNamespace(export_only=False), True),
        (False, "pk", _col("ID"), False),
    ],
    ids=[f"U230-BB-0{i}" for i in range(1, 7)],
)
def test_is_configurable(export, name, column, expected):
    form = TablePreferencesForm(table=_base(), export=export)
    assert form._is_configurable(name, column) is expected
