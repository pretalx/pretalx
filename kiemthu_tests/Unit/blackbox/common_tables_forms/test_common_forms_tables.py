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


# ---------- U016: TablePreferencesForm.__init__ ----------


def test_U016_BB_01():
    table = _base(
        ordering=[{"column": "title", "direction": "desc"}],
        default_columns=["title", "zzz"],
    )
    form = TablePreferencesForm(table=table)
    assert _names(form.shown_columns) == ["title"]
    assert _names(form.hidden_columns) == ["state"]
    assert form.sort_levels == [{"column": "title", "direction": "desc", "numeric": False}]
    assert form.default_columns == ["title"]


def test_U016_BB_02():
    form = TablePreferencesForm(
        table=_base(), selected=["state", "title"], ordering=["state"]
    )
    assert _names(form.shown_columns) == ["state", "title"]
    assert form.hidden_columns == []
    assert form.sort_levels == [{"column": "state", "direction": "asc", "numeric": False}]
    assert form.default_columns == ["state", "title"]


def test_U016_BB_03():
    columns = {
        "title": _col("Title"),
        "code": _col("ID"),
        "c": _col("C", exclude_from_export=True),
    }
    table = _table(columns, fields=("title", "code"))
    form = TablePreferencesForm(table=table, export=True, selected=[])
    names = _names(form.shown_columns) + _names(form.hidden_columns)
    assert "code" not in names
    assert "c" not in names
    assert form.default_columns == ["title"]


def test_U016_BB_04():
    with pytest.raises(ValueError, match="No table provided to TablePreferencesForm"):
        TablePreferencesForm(table=None)


@pytest.mark.parametrize(
    "ordering, expected",
    [
        (["unknown", "title"], [("title", "asc")]),
        ([], []),
        (["state"], [("state", "asc")]),
    ],
    ids=["U016-BB-05", "U016-BB-07", "U016-BB-09"],
)
def test_sort_levels_base(ordering, expected):
    form = TablePreferencesForm(table=_base(), ordering=ordering)
    assert [(lv["column"], lv["direction"]) for lv in form.sort_levels] == expected


@pytest.mark.xfail(reason="NGHI LỖI: KeyError khi cột không có trong canonical_column_names", strict=True)
def test_U016_BB_06():
    columns = {"title": _col("Title"), "x": _col("X")}
    table = _table(columns, canonical=["title"])
    form = TablePreferencesForm(table=table)
    names = _names(form.shown_columns)
    assert "x" not in names or names[-1] == "x"


@pytest.mark.parametrize(
    "ordering, expected",
    [
        (list("abcde"), [(c, "asc") for c in "abcde"]),
        (["a", "b", "c", "-d"], [("a", "asc"), ("b", "asc"), ("c", "asc"), ("d", "desc")]),
        (list("abcdef"), [(c, "asc") for c in "abcde"]),
    ],
    ids=["U016-BB-08", "U016-BB-10", "U016-BB-11"],
)
def test_sort_levels_six(ordering, expected):
    form = TablePreferencesForm(table=_six(), ordering=ordering)
    assert [(lv["column"], lv["direction"]) for lv in form.sort_levels] == expected


# ---------- U230: TablePreferencesForm._is_configurable ----------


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
