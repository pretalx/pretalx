"""V2-058 (CSVSerializer.format_value) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): value (kiểu), options['list_delimiter']
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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

@pytest.mark.parametrize(
    "options, value, expected",
    [
        ({}, None, ""),
        ({"list_delimiter": "newline"}, ["a", None, True], "a\n\nYes"),
        ({"list_delimiter": "comma"}, ("a", "b"), "a, b"),
        ({"list_delimiter": "xyz"}, ["a", "b"], "a\nb"),
        ({}, dt.datetime(2024, 1, 1, 12, 0), "2024-01-01T12:00:00"),
    ],
    ids=["V2-058-BB-01", "V2-058-BB-03", "V2-058-BB-04", "V2-058-BB-05", "V2-058-BB-07"],
)
def test_csv_format_value(options, value, expected):
    assert _csv(**options).format_value(value) == expected

def test_V2_058_BB_02():
    serializer = _csv()
    assert serializer.format_value(True) == "Yes"
    assert serializer.format_value(False) == "No"

def test_V2_058_BB_06():
    with timezone.override("Europe/Berlin"):
        result = _csv().format_value(dt.datetime(2024, 1, 1, 12, 0, tzinfo=UTC))
    assert result == "2024-01-01T13:00:00+01:00"

def test_V2_058_BB_08():
    serializer = _csv()
    assert serializer.format_value(dt.date(2024, 1, 2)) == "2024-01-02"
    assert serializer.format_value(dt.time(9, 5)) == "09:05:00"

def test_V2_058_BB_09():
    serializer = _csv()
    assert serializer.format_value(0) == "0"
    assert serializer.format_value(Decimal("1.50")) == "1.50"
