import uuid
from types import SimpleNamespace

import pytest
from django.core.files.base import ContentFile
from django.http import FileResponse, HttpResponse
from freezegun import freeze_time

from pretalx.common.forms.exports import TablePickerForm
from pretalx.orga.views.exports import (
    ExportDownloadMixin,
    HtmlExportDownloadView,
    TableExportView,
)
from tests.factories import CachedFileFactory, EventFactory, TableExportFactory
from tests.utils import make_orga_user, make_request, make_view

PATCH = "pretalx.orga.views.exports."
CACHE_KEY = "schedule_export_cached_file"


def _table(name):
    return type(name, (), {})


def _queryset(event, mocker, usable):
    mocker.patch(PATCH + "usable_export_tables", return_value=[_table(n) for n in usable])
    request = make_request(event, user=make_orga_user(event))
    return set(make_view(TableExportView, request).get_queryset())


@pytest.mark.django_db
def test_U373_BB_01(mocker):
    event = EventFactory()
    e1 = TableExportFactory(event=event, table="SubmissionTable")
    e3 = TableExportFactory(event=event, table="SubmissionTable")
    assert {e1, e3} <= _queryset(event, mocker, ["SubmissionTable"])


@pytest.mark.django_db
def test_U373_BB_02(mocker):
    event = EventFactory()
    e1 = TableExportFactory(event=event, table="SubmissionTable")
    TableExportFactory(event=event, table="SpeakerTable")
    assert _queryset(event, mocker, ["SubmissionTable"]) == {e1}


@pytest.mark.django_db
@pytest.mark.parametrize("other_event", [True, False], ids=["U373-BB-03", "U373-BB-05"])
def test_table_export_queryset_single(mocker, other_event):
    event = EventFactory()
    e1 = TableExportFactory(event=event, table="SubmissionTable")
    if other_event:
        TableExportFactory(event=EventFactory(), table="SubmissionTable")
    assert _queryset(event, mocker, ["SubmissionTable"]) == {e1}


@pytest.mark.django_db
def test_U373_BB_04(mocker):
    event = EventFactory()
    TableExportFactory(event=event, table="SubmissionTable")
    assert _queryset(event, mocker, []) == set()


def _picker(table_class, choices):
    view = make_view(TableExportView, make_request(None))
    view.__dict__["export_table_class"] = table_class
    view.__dict__["export_table_choices"] = choices
    return view.table_picker_form


def test_U374_BB_01():
    assert _picker(_table("SubmissionTable"), [("SubmissionTable", "Sessions")]) is None


@pytest.mark.parametrize(
    "choices",
    [
        [("SubmissionTable", "Sessions"), ("SpeakerTable", "Speakers")],
        [],
        [("SubmissionTable", "Sessions")],
    ],
    ids=["U374-BB-02", "U374-BB-03", "U374-BB-04"],
)
def test_table_picker_form(choices):
    form = _picker(None, choices)
    assert isinstance(form, TablePickerForm)
    assert list(form.fields["table"].choices) == choices


class _Export(ExportDownloadMixin):
    def __init__(self, name):
        self.name = name

    def get_export_name(self):
        return self.name


@pytest.mark.parametrize(
    "name, tz, now, expected",
    [
        ("Sessions list", "UTC", "2026-12-03 14:05:30", "demo_sessions-list_2026-12-03_14-05.csv"),
        ("!!!", "UTC", "2026-12-03 14:05:30", "demo_export_2026-12-03_14-05.csv"),
        ("Sessions list", "Europe/Berlin", "2026-12-03 23:00:00", "demo_sessions-list_2026-12-04_00-00.csv"),
        ("Sessions list", "Europe/Berlin", "2026-12-03 22:59:59", "demo_sessions-list_2026-12-03_23-59.csv"),
    ],
    ids=["U375-BB-01", "U375-BB-02", "U375-BB-03", "U375-BB-04"],
)
def test_async_download_filename(name, tz, now, expected):
    import zoneinfo

    view = _Export(name)
    view.request = SimpleNamespace(event=SimpleNamespace(slug="demo", tz=zoneinfo.ZoneInfo(tz)))
    view.__dict__["serializer"] = SimpleNamespace(extension="csv")
    with freeze_time(now):
        assert view.get_async_download_filename() == expected


def _html_get(event, mocker, params=None):
    handle = mocker.patch.object(
        HtmlExportDownloadView, "handle_async_download", return_value=HttpResponse("async")
    )
    path = "/" + ("?" + "&".join(f"{k}={v}" for k, v in params.items()) if params else "")
    request = make_request(event, user=make_orga_user(event), path=path)
    response = make_view(HtmlExportDownloadView, request).get(request, event.slug)
    return response, handle


@pytest.mark.django_db
def test_U190_BB_01(mocker):
    event = EventFactory()
    cached = CachedFileFactory()
    cached.file.save("x.zip", ContentFile(b"zip"))
    event.cache.set(CACHE_KEY, str(cached.id), None)
    spy = mocker.spy(event.cache, "get")
    __, handle = _html_get(event, mocker, {"async_id": "xyz"})
    spy.assert_not_called()
    handle.assert_called_once()
    assert handle.call_args.args[0].GET["async_id"] == "xyz"


@pytest.mark.django_db
def test_U190_BB_02(mocker):
    event = EventFactory()
    cached = CachedFileFactory()
    cached.file.save("x.zip", ContentFile(b"zipcontent"))
    event.cache.set(CACHE_KEY, str(cached.id), None)
    response, handle = _html_get(event, mocker)
    assert isinstance(response, FileResponse) and response.status_code == 200
    assert b"".join(response.streaming_content) == b"zipcontent"
    assert event.cache.get(CACHE_KEY) == str(cached.id)
    handle.assert_not_called()


@pytest.mark.django_db
def test_U190_BB_03(mocker):
    event = EventFactory()
    event.cache.delete(CACHE_KEY)
    response, handle = _html_get(event, mocker)
    handle.assert_called_once()
    assert response.content == b"async"


@pytest.mark.django_db
def test_U190_BB_04(mocker):
    event = EventFactory()
    event.cache.set(CACHE_KEY, str(uuid.uuid4()), None)
    delete = mocker.spy(event.cache, "delete")
    __, handle = _html_get(event, mocker)
    delete.assert_called_once_with(CACHE_KEY)
    handle.assert_called_once()


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: 'not-a-uuid' gây ValidationError thay vì xoá cache", strict=True)
def test_U190_BB_05(mocker):
    event = EventFactory()
    event.cache.set(CACHE_KEY, "not-a-uuid", None)
    delete = mocker.spy(event.cache, "delete")
    __, handle = _html_get(event, mocker)
    delete.assert_called_once_with(CACHE_KEY)
    handle.assert_called_once()
