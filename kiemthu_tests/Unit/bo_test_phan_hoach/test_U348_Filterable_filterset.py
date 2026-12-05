# U348 (Filterable.filterset) — Bộ test Phân hoạch
import uuid
from types import SimpleNamespace
import pytest
from django.core.files.base import ContentFile
from django.http import FileResponse
from django.views.generic.base import ContextMixin
from pretalx.common.tables.filters import TableFilter, TableFilterSet
from pretalx.common.text.phrases import phrases
from pretalx.common.views.mixins import (
    ActionConfirmMixin,
    AsyncFileDownloadMixin,
    AsyncTaskProgressMixin,
    Filterable,
)
from tests.factories import CachedFileFactory, EventFactory
from tests.utils import make_request, make_view


M = "pretalx.common.views.mixins"

ERR = "/err/"

class _Confirm(ActionConfirmMixin, ContextMixin):
    pass

class _Download(AsyncFileDownloadMixin):
    def get_error_redirect_url(self):
        return ERR

@pytest.fixture
def media(settings, tmp_path):
    settings.MEDIA_ROOT = tmp_path

def _cached(request, *, content=b"data", other_session=False, filename="export.zip"):
    cf = CachedFileFactory(filename=filename)
    if other_session:
        cf.session_key = "other!" + _Download().async_download_salt
    else:
        cf.bind_to_session(request, _Download().async_download_salt)
    if content:
        cf.file.save(filename, ContentFile(content), save=False)
    cf.save()
    return cf

def _assert_error(mocker, msgs, response, text):
    msgs.error.assert_called_once_with(mocker.ANY, text)
    assert response.status_code == 302
    assert response.url == ERR

def _result(ready, successful=False, result=None, state="SUCCESS", info=None):
    return SimpleNamespace(
        ready=lambda: ready,
        successful=lambda: successful,
        result=result,
        state=state,
        info=info,
        id="t1",
    )

def _status(mocker, request, res, view_cls=_Download):
    view = make_view(view_cls, request)
    mocker.patch.object(view, "_get_async_result", return_value=res)
    return view

HX = {"HX-Request": "true"}

class _Progress(AsyncTaskProgressMixin):
    def get_task_success_url(self, result):
        return "/ok/"

    def get_task_error_url(self):
        return ERR


@pytest.mark.django_db
def test_U348_BB_01():
    class V(Filterable):
        filter_table = "submission"

        def get_view_filters(self, context):
            return [TableFilter(name="state", param="state")]

    event = EventFactory()
    view = make_view(V, make_request(event, path="/?state=accepted"))
    fs = view.filterset
    assert isinstance(fs, TableFilterSet)
    assert fs.data is view.request.GET
    assert fs.form_id == "filter-form-submission"
    assert fs.context.event == event


def test_U348_BB_02():
    class V(Filterable):
        def get_view_filters(self, context):
            return []

    view = make_view(V, make_request(None))
    assert view.filterset is None
