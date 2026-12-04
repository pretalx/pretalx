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


# ---------- U334: TableSerializer.__init__ ----------


def test_U334_BB_01():
    event = _event()
    serializer = CSVSerializer(event, options=None)
    assert serializer.options == {"delimiter": ",", "list_delimiter": "newline"}
    assert serializer.event is event


def test_U334_BB_02():
    serializer = CSVSerializer(_event(("en", "de")), options={"delimiter": ";"})
    assert serializer.options == {
        "locale": "en",
        "delimiter": ";",
        "list_delimiter": "newline",
    }


def test_U334_BB_03():
    serializer = CSVSerializer(_event(("en", "de")), options={"foo": 1})
    assert serializer.options["foo"] == 1


@pytest.mark.parametrize(
    "locales, expected",
    [(("en",), {}), (("en", "de"), {"locale": "__all__"})],
    ids=["U334-BB-04", "U334-BB-05"],
)
def test_json_serializer_init(locales, expected):
    assert JSONSerializer(_event(locales), options=None).options == expected


# ---------- U135: CSVSerializer.format_value ----------


@pytest.mark.parametrize(
    "options, value, expected",
    [
        ({}, None, ""),
        ({"list_delimiter": "newline"}, ["a", None, True], "a\n\nYes"),
        ({"list_delimiter": "comma"}, ("a", "b"), "a, b"),
        ({"list_delimiter": "xyz"}, ["a", "b"], "a\nb"),
        ({}, dt.datetime(2024, 1, 1, 12, 0), "2024-01-01T12:00:00"),
    ],
    ids=["U135-BB-01", "U135-BB-03", "U135-BB-04", "U135-BB-05", "U135-BB-07"],
)
def test_csv_format_value(options, value, expected):
    assert _csv(**options).format_value(value) == expected


def test_U135_BB_02():
    serializer = _csv()
    assert serializer.format_value(True) == "Yes"
    assert serializer.format_value(False) == "No"


def test_U135_BB_06():
    with timezone.override("Europe/Berlin"):
        result = _csv().format_value(dt.datetime(2024, 1, 1, 12, 0, tzinfo=UTC))
    assert result == "2024-01-01T13:00:00+01:00"


def test_U135_BB_08():
    serializer = _csv()
    assert serializer.format_value(dt.date(2024, 1, 2)) == "2024-01-02"
    assert serializer.format_value(dt.time(9, 5)) == "09:05:00"


def test_U135_BB_09():
    serializer = _csv()
    assert serializer.format_value(0) == "0"
    assert serializer.format_value(Decimal("1.50")) == "1.50"


# ---------- U074: XLSXSerializer.format_value ----------


@pytest.mark.parametrize(
    "options, value, expected",
    [
        ({"list_delimiter": "newline"}, [True, False], "Yes\nNo"),
        ({"list_delimiter": "comma"}, [None, None], ", "),
        ({"list_delimiter": None}, ["a", "b"], "a\nb"),
        ({}, dt.datetime(1800, 1, 1, 10, 0), "1800-01-01T10:00:00"),
        ({}, dt.date(1899, 12, 31), "1899-12-31"),
    ],
    ids=[
        "U074-BB-01",
        "U074-BB-02",
        "U074-BB-03",
        "U074-BB-08",
        "U074-BB-10",
    ],
)
def test_xlsx_format_value(options, value, expected):
    assert _xlsx(**options).format_value(value) == expected


def test_U074_BB_04():
    with timezone.override("Europe/Berlin"):
        result = _xlsx().format_value(dt.datetime(2024, 1, 1, 12, tzinfo=UTC))
    assert result.hour == 13
    assert result.utcoffset() == dt.timedelta(hours=1)


@pytest.mark.parametrize(
    "value",
    [dt.date(2024, 1, 2), dt.date(1900, 1, 1), dt.date(1901, 1, 1)],
    ids=["U074-BB-05", "U074-BB-09", "U074-BB-11"],
)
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


# ---------- U023: XLSXSerializer.render ----------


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


@pytest.mark.parametrize(
    "export_name, expected",
    [("A" * 31, "A" * 31), ("A" * 32, "A" * 31)],
    ids=["U023-BB-09", "U023-BB-13"],
)
def test_xlsx_render_sheet_name(xlsx_spies, export_name, expected):
    _render([["ID", "Title"], ["S1", "T"]], export_name=export_name)
    assert _sheet_name(xlsx_spies) == expected


def test_U023_BB_10(xlsx_spies):
    _render([["ID", "Title"]])
    assert xlsx_spies["autofilter"].call_args.args[1:] == (0, 0, 0, 1)
    assert _cell_calls(xlsx_spies["write_string"], 1, 0) == []


def test_U023_BB_14(xlsx_spies):
    _render([["ID", "Title"], ["S1", "T"]])
    assert _cell_calls(xlsx_spies["write_string"], 1, 0)[0].args[3] == "S1"
    assert _cell_calls(xlsx_spies["write_string"], 1, 1)[0].args[3] == "T"
    assert xlsx_spies["autofilter"].call_args.args[1:] == (0, 0, 1, 1)


@pytest.mark.parametrize(
    "width, expected",
    [(64, None), (500, 500), (65, 65), (499, 499), (501, 500)],
    ids=["U023-BB-11", "U023-BB-12", "U023-BB-15", "U023-BB-16", "U023-BB-17"],
)
def test_xlsx_render_column_width(xlsx_spies, mocker, width, expected):
    mocker.patch.object(
        XLSXSerializer, "text_width", side_effect=lambda text: width if text == "S1" else 0
    )
    _render([["ID", "Title"], ["S1", "T"]])
    col0 = [c.args[1:] for c in xlsx_spies["set_column_pixels"].call_args_list if c.args[1] == 0]
    assert col0 == ([] if expected is None else [(0, 0, expected)])


# ---------- U207: filters_to_querydict ----------


def test_U207_BB_01():
    data = filters_to_querydict(None)
    assert len(data) == 0
    assert data._mutable is True


@pytest.mark.parametrize(
    "filters, key, expected",
    [
        ({}, None, None),
        ({"state": ["a", "b"]}, "state", ["a", "b"]),
        ({"state": []}, "state", []),
        ({"state": ["a"]}, "state", ["a"]),
        ({"state": (1, 2)}, "state", ["1", "2"]),
    ],
    ids=["U207-BB-02", "U207-BB-04", "U207-BB-05", "U207-BB-06", "U207-BB-07"],
)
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


# ---------- U335: render_export ----------


@pytest.fixture
def export_event():
    event = EventFactory(timezone="Europe/Berlin")
    SubmissionFactory(event=event, title="Talk")
    return event


def _config(**kwargs):
    return {"serializer": "csv", "table": "SubmissionTable", "columns": ["title"], **kwargs}


@pytest.mark.django_db
def test_U335_BB_01(export_event, mocker):
    seen = {}
    original = CSVSerializer.export

    def spy_export(self, table, file):
        seen["tz"] = timezone.get_current_timezone_name()
        return original(self, table, file)

    mocker.patch.object(CSVSerializer, "export", spy_export)
    file = io.BytesIO()
    render_export(export_event, make_orga_user(export_event), _config(), file)
    assert file.getvalue().decode("utf-8-sig").splitlines()[0] == "ID,Title"
    assert seen["tz"] == "Europe/Berlin"


@pytest.mark.django_db
def test_U335_BB_02(export_event):
    file = io.BytesIO()
    config = _config(serializer_options={"delimiter": ";"})
    render_export(export_event, make_orga_user(export_event), config, file)
    assert file.getvalue().decode("utf-8-sig").splitlines()[0] == "ID;Title"


@pytest.mark.django_db
@pytest.mark.parametrize(
    "config, orga, message",
    [
        ({"serializer": "pdf"}, True, "unknown format"),
        (_config(table="Unknown"), True, "unknown table"),
        (_config(), False, "permission denied"),
    ],
    ids=["U335-BB-03", "U335-BB-04", "U335-BB-05"],
)
def test_render_export_errors(export_event, config, orga, message):
    user = make_orga_user(export_event) if orga else UserFactory()
    file = io.BytesIO()
    with pytest.raises(ExportError, match=message):
        render_export(export_event, user, config, file)
    assert file.getvalue() == b""
