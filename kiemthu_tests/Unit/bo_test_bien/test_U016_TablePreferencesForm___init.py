# U016 (TablePreferencesForm.__init__) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('ordering, expected', [([], []), (['state'], [('state', 'asc')])], ids=['U016-BB-07', 'U016-BB-09'])
def test_sort_levels_base(ordering, expected):
    form = TablePreferencesForm(table=_base(), ordering=ordering)
    assert [(lv["column"], lv["direction"]) for lv in form.sort_levels] == expected


@pytest.mark.parametrize('ordering, expected', [(list('abcde'), [(c, 'asc') for c in 'abcde']), (['a', 'b', 'c', '-d'], [('a', 'asc'), ('b', 'asc'), ('c', 'asc'), ('d', 'desc')]), (list('abcdef'), [(c, 'asc') for c in 'abcde'])], ids=['U016-BB-08', 'U016-BB-10', 'U016-BB-11'])
def test_sort_levels_six(ordering, expected):
    form = TablePreferencesForm(table=_six(), ordering=ordering)
    assert [(lv["column"], lv["direction"]) for lv in form.sort_levels] == expected
