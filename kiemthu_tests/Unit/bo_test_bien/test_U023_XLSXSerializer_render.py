# U023 (XLSXSerializer.render) — Bộ test Biên & Cận biên


import datetime as dt


import io


from decimal import Decimal


from types import SimpleNamespace


import pytest


from django.utils import timezone


from i18nfield.strings import LazyI18nString


from xlsxwriter.worksheet import Worksheet


from xlsxwriter.workbook import Workbook


from pretalx.common.tables.export import (
    CSVSerializer,
    ExportError,
    JSONSerializer,
    XLSXSerializer,
    filters_to_querydict,
    render_export,
)


from tests.factories import EventFactory, SubmissionFactory, UserFactory


from tests.utils import make_orga_user


UTC = dt.UTC


def _event(locales=("en",)):
    names = {"en": "English", "de": "Deutsch"}
    return SimpleNamespace(
        locales=list(locales),
        locale="en",
        named_locales=[(code, names[code]) for code in locales],
    )


def _csv(**options):
    return CSVSerializer(_event(), options=options or None)


def _xlsx(**options):
    return XLSXSerializer(_event(), options=options or None)


@pytest.fixture
def xlsx_spies(mocker):
    names = (
        "write_string",
        "write_url",
        "write_boolean",
        "write_datetime",
        "write_number",
        "autofilter",
        "freeze_panes",
        "set_column_pixels",
    )
    spies = {name: mocker.spy(Worksheet, name) for name in names}
    spies["add_worksheet"] = mocker.spy(Workbook, "add_worksheet")
    spies["set_properties"] = mocker.spy(Workbook, "set_properties")
    return spies


def _render(rows, export_name="Sessions"):
    table = SimpleNamespace(export_name=export_name, as_values=lambda: iter(rows))
    file = io.BytesIO()
    XLSXSerializer(_event()).render(table, file=file)
    return file


def _cell_calls(spy, row, col):
    return [c for c in spy.call_args_list if c.args[1:3] == (row, col)]


def _sheet_name(spies):
    return spies["add_worksheet"].spy_return.name


@pytest.fixture
def export_event():
    event = EventFactory(timezone="Europe/Berlin")
    SubmissionFactory(event=event, title="Talk")
    return event


def _config(**kwargs):
    return {"serializer": "csv", "table": "SubmissionTable", "columns": ["title"], **kwargs}


@pytest.mark.parametrize('export_name, expected', [('A' * 31, 'A' * 31), ('A' * 32, 'A' * 31)], ids=['U023-BB-09', 'U023-BB-13'])
def test_xlsx_render_sheet_name(xlsx_spies, export_name, expected):
    _render([["ID", "Title"], ["S1", "T"]], export_name=export_name)
    assert _sheet_name(xlsx_spies) == expected


def test_U023_BB_10(xlsx_spies):
    _render([["ID", "Title"]])
    assert xlsx_spies["autofilter"].call_args.args[1:] == (0, 0, 0, 1)
    assert _cell_calls(xlsx_spies["write_string"], 1, 0) == []


@pytest.mark.parametrize('width, expected', [(64, None), (500, 500), (65, 65), (499, 499), (501, 500)], ids=['U023-BB-11', 'U023-BB-12', 'U023-BB-15', 'U023-BB-16', 'U023-BB-17'])
def test_xlsx_render_column_width(xlsx_spies, mocker, width, expected):
    mocker.patch.object(
        XLSXSerializer, "text_width", side_effect=lambda text: width if text == "S1" else 0
    )
    _render([["ID", "Title"], ["S1", "T"]])
    col0 = [c.args[1:] for c in xlsx_spies["set_column_pixels"].call_args_list if c.args[1] == 0]
    assert col0 == ([] if expected is None else [(0, 0, expected)])


def test_U023_BB_14(xlsx_spies):
    _render([["ID", "Title"], ["S1", "T"]])
    assert _cell_calls(xlsx_spies["write_string"], 1, 0)[0].args[3] == "S1"
    assert _cell_calls(xlsx_spies["write_string"], 1, 1)[0].args[3] == "T"
    assert xlsx_spies["autofilter"].call_args.args[1:] == (0, 0, 1, 1)
