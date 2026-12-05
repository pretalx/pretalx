# U074 (XLSXSerializer.format_value) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('options, value, expected', [({'list_delimiter': 'newline'}, [True, False], 'Yes\nNo'), ({'list_delimiter': 'comma'}, [None, None], ', '), ({'list_delimiter': None}, ['a', 'b'], 'a\nb'), ({}, dt.datetime(1800, 1, 1, 10, 0), '1800-01-01T10:00:00')], ids=['U074-BB-01', 'U074-BB-02', 'U074-BB-03', 'U074-BB-08'])
def test_xlsx_format_value(options, value, expected):
    assert _xlsx(**options).format_value(value) == expected


def test_U074_BB_04():
    with timezone.override("Europe/Berlin"):
        result = _xlsx().format_value(dt.datetime(2024, 1, 1, 12, tzinfo=UTC))
    assert result.hour == 13
    assert result.utcoffset() == dt.timedelta(hours=1)


@pytest.mark.parametrize('value', [dt.date(2024, 1, 2)], ids=['U074-BB-05'])
def test_xlsx_format_value_keeps_date(value):
    result = _xlsx().format_value(value)
    assert result == value
    assert type(result) is dt.date


def test_U074_BB_06():
    serializer = _xlsx()
    for value in (None, True, 5, 1.5, Decimal("2"), dt.time(8, 0)):
        result = serializer.format_value(value)
        assert result == value
        assert type(result) is type(value)


def test_U074_BB_07():
    serializer = _xlsx()
    assert serializer.format_value("abc") == "abc"
    assert serializer.format_value(LazyI18nString({"en": "X"})) == "X"
