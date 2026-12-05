"""V2-160 (filters_to_querydict) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: filters (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U207 (filters_to_querydict) — Bộ test Phân hoạch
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


def test_U207_BB_01():
    data = filters_to_querydict(None)
    assert len(data) == 0
    assert data._mutable is True


@pytest.mark.parametrize('filters, key, expected', [({}, None, None), ({'state': ['a', 'b']}, 'state', ['a', 'b'])], ids=['U207-BB-02', 'U207-BB-04'])
def test_filters_to_querydict_lists(filters, key, expected):
    data = filters_to_querydict(filters)
    if key is None:
        assert len(data) == 0
    else:
        assert key in data
        assert data.getlist(key) == expected


def test_U207_BB_03():
    data = filters_to_querydict({"q": "x", "n": 5})
    assert data["q"] == "x"
    assert data["n"] == "5"
