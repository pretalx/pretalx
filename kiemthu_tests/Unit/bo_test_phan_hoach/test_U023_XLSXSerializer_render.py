# U023 (XLSXSerializer.render) — Bộ test Phân hoạch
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


def test_U023_BB_01(xlsx_spies):
    file = _render([["ID", "Title"], ["S1", "T1"], ["S2", "T2"], ["S3", "T3"]])
    assert file.getvalue()[:2] == b"PK"
    assert _sheet_name(xlsx_spies) == "Sessions"
    header_calls = [c for c in xlsx_spies["write_string"].call_args_list if c.args[1] == 0]
    assert all(c.args[4].bold for c in header_calls)
    xlsx_spies["freeze_panes"].assert_called_once_with(xlsx_spies["freeze_panes"].call_args.args[0], 1, 0)
    assert _cell_calls(xlsx_spies["write_string"], 1, 1)[0].args[3] == "T1"
    assert xlsx_spies["autofilter"].call_args.args[1:] == (0, 0, 3, 1)
    xlsx_spies["set_properties"].assert_called_once()
    assert xlsx_spies["set_properties"].call_args.args[1] == {"title": "Sessions", "author": "pretalx"}
    xlsx_spies["set_column_pixels"].assert_not_called()


def test_U023_BB_02(xlsx_spies):
    _render([["ID", "Title"], ["S1", None]], export_name="a/b:c?")
    assert _sheet_name(xlsx_spies) == "abc"
    for name in ("write_string", "write_url", "write_boolean", "write_datetime", "write_number"):
        assert _cell_calls(xlsx_spies[name], 1, 1) == []


def test_U023_BB_03(xlsx_spies):
    _render([["ID", "Title"], ["S1", "a\nb"]], export_name=None)
    assert _sheet_name(xlsx_spies) == "Sheet1"
    call = _cell_calls(xlsx_spies["write_string"], 1, 1)[0]
    assert call.args[3] == "a\nb"
    assert call.args[4].text_wrap


def test_U023_BB_04(xlsx_spies):
    _render([["ID", "Link"], ["S1", "https://x.org/a"]])
    assert _cell_calls(xlsx_spies["write_url"], 1, 1)[0].args[3] == "https://x.org/a"


def test_U023_BB_05(xlsx_spies):
    _render([["ID", "Flag"], ["S1", True]])
    call = _cell_calls(xlsx_spies["write_boolean"], 1, 1)[0]
    assert call.args[3] is True
    assert call.args[4].checkbox


def test_U023_BB_06(xlsx_spies):
    values = [dt.datetime(2024, 1, 2, 9, 30), dt.date(2024, 1, 2), dt.time(9, 30)]
    _render([["A", "B", "C"], values])
    formats = [
        _cell_calls(xlsx_spies["write_datetime"], 1, col)[0].args[4].num_format
        for col in range(3)
    ]
    assert formats == ["yyyy-mm-dd hh:mm", "yyyy-mm-dd", "hh:mm"]


def test_U023_BB_07(xlsx_spies):
    _render([["ID", "Score"], ["S1", Decimal("2.5")]])
    assert _cell_calls(xlsx_spies["write_number"], 1, 1)[0].args[3] == Decimal("2.5")


@pytest.mark.filterwarnings("ignore:Ignoring URL")
def test_U023_BB_08(xlsx_spies):
    url = "https://x.org/" + "a" * 3000
    _render([["ID", "Link"], ["S1", url]])
    assert _cell_calls(xlsx_spies["write_url"], 1, 1)
    assert _cell_calls(xlsx_spies["write_string"], 1, 1)[0].args[3] == url
