# U335 (render_export) — Bộ test Phân hoạch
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
