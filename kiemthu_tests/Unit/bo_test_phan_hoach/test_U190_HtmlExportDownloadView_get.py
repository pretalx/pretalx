# U190 (HtmlExportDownloadView.get) — Bộ test Phân hoạch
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
from tests.factories import EventFactory, TeamFactory, UserFactory
from tests.utils import make_orga_user


@pytest.fixture
def event():
    return EventFactory(name="Demo")

@pytest.fixture
def orga_user(event):
    return make_orga_user(event)

@pytest.fixture
def make_reviewer(event):
    """Tạo user thuộc một team reviewer của event."""

    def _make(tracks=(), user=None, **team_kwargs):
        team_kwargs.setdefault("can_change_submissions", False)
        team = TeamFactory(
            organiser=event.organiser, all_events=True, is_reviewer=True, **team_kwargs
        )
        user = user or UserFactory()
        team.members.add(user)
        if tracks:
            team.limit_tracks.set(tracks)
        return user

    return _make


PATCH = "pretalx.orga.views.exports."

CACHE_KEY = "schedule_export_cached_file"

def _table(name):
    return type(name, (), {})

def _queryset(event, mocker, usable):
    mocker.patch(PATCH + "usable_export_tables", return_value=[_table(n) for n in usable])
    request = make_request(event, user=make_orga_user(event))
    return set(make_view(TableExportView, request).get_queryset())

def _picker(table_class, choices):
    view = make_view(TableExportView, make_request(None))
    view.__dict__["export_table_class"] = table_class
    view.__dict__["export_table_choices"] = choices
    return view.table_picker_form

class _Export(ExportDownloadMixin):
    def __init__(self, name):
        self.name = name

    def get_export_name(self):
        return self.name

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
