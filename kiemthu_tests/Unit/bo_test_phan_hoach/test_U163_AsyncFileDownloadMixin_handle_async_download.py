# U163 (AsyncFileDownloadMixin.handle_async_download) — Bộ test Phân hoạch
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
def test_U163_BB_01(media):
    request = make_request(None)
    cf = _cached(request)
    request.GET = request.GET.copy()
    request.GET["cached_file"] = str(cf.id)
    response = make_view(_Download, request).handle_async_download(request)
    assert isinstance(response, FileResponse)
    assert "attachment" in response["Content-Disposition"]
    assert "export.zip" in response["Content-Disposition"]


def test_U163_BB_02(mocker):
    request = make_request(None, path="/?cached_file=&async_id=t1")
    view = make_view(_Download, request)
    check = mocker.patch.object(view, "_check_task_status", return_value="R")
    assert view.handle_async_download(request) == "R"
    check.assert_called_once_with(request, "t1")


def test_U163_BB_03(mocker):
    request = make_request(None)
    view = make_view(_Download, request)
    start = mocker.patch.object(view, "start_async_download", return_value="R")
    assert view.handle_async_download(request) == "R"
    start.assert_called_once_with(request)


@pytest.mark.django_db
@pytest.mark.parametrize(
    "kind",
    ["abc", "random", "empty", "other"],
    ids=["U163-BB-04", "U163-BB-05", "U163-BB-06", "U163-BB-07"],
)
def test_handle_async_download_not_found(kind, mocker, media):
    msgs = mocker.patch(f"{M}.messages")
    request = make_request(None)
    if kind == "abc":
        value = "abc"
    elif kind == "random":
        value = str(uuid.uuid4())
    else:
        value = str(_cached(request, content=b"" if kind == "empty" else b"x",
                            other_session=kind == "other").id)
    request.GET = request.GET.copy()
    request.GET["cached_file"] = value
    response = make_view(_Download, request).handle_async_download(request)
    _assert_error(mocker, msgs, response, "Export file not found. Please try again.")
