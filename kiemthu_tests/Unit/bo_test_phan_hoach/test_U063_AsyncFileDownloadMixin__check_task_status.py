# U063 (AsyncFileDownloadMixin._check_task_status) — Bộ test Phân hoạch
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
def test_U063_BB_01(mocker, media):
    rend = mocker.patch(f"{M}.render", return_value="R")
    request = make_request(None, path="/dl/?async_id=t1", headers=HX)
    cf = _cached(request)
    view = _status(mocker, request, _result(True, True, str(cf.id)))
    assert view._check_task_status(request, "t1") == "R"
    _, tpl, ctx = rend.call_args.args
    assert tpl == "orga/includes/async_download.html#success"
    assert ctx["async_id"] == "t1"
    assert ctx["download_url"] == f"/dl/?cached_file={cf.id}"


@pytest.mark.django_db
def test_U063_BB_02(mocker, media):
    request = make_request(None, path="/dl/?async_id=t1")
    cf = _cached(request)
    view = _status(mocker, request, _result(True, True, str(cf.id)))
    response = view._check_task_status(request, "t1")
    assert isinstance(response, FileResponse)
    assert "attachment" in response["Content-Disposition"]


def test_U063_BB_03(mocker):
    rend = mocker.patch(f"{M}.render", return_value="R")
    request = make_request(None, path="/dl/?async_id=t1", headers=HX)
    view = _status(mocker, request, _result(False))
    mocker.patch.object(view, "get_async_download_context", return_value={"title": "X"})
    view._check_task_status(request, "t1")
    _, tpl, ctx = rend.call_args.args
    assert tpl == "orga/includes/async_download.html#waiting-spinner"
    assert ctx == {"async_id": "t1", "title": "X"}


def test_U063_BB_04(mocker):
    rend = mocker.patch(f"{M}.render", return_value="R")
    request = make_request(None, path="/dl/?async_id=t1")
    _status(mocker, request, _result(False))._check_task_status(request, "t1")
    _, tpl, ctx = rend.call_args.args
    assert tpl == "orga/includes/async_download_waiting.html"
    assert ctx["async_id"] == "t1"


def test_U063_BB_05(mocker):
    rend = mocker.patch(f"{M}.render", return_value="R")
    request = make_request(None, path="/dl/?async_id=t1", headers=HX)
    _status(mocker, request, _result(True, False))._check_task_status(request, "t1")
    _, tpl, ctx = rend.call_args.args
    assert tpl == "orga/includes/async_download.html#error"
    assert ctx["back_url"] == ERR


@pytest.mark.django_db
@pytest.mark.parametrize(
    "case",
    ["failed", "none", "notuuid", "empty"],
    ids=["U063-BB-06", "U063-BB-07", "U063-BB-08", "U063-BB-09"],
)
def test_check_task_status_failed(case, mocker, media):
    msgs = mocker.patch(f"{M}.messages")
    request = make_request(None, path="/dl/?async_id=t1")
    if case == "failed":
        res = _result(True, False)
    elif case == "none":
        res = _result(True, True, None)
    elif case == "notuuid":
        res = _result(True, True, "not-a-uuid")
    else:
        res = _result(True, True, str(_cached(request, content=b"").id))
    response = _status(mocker, request, res)._check_task_status(request, "t1")
    _assert_error(mocker, msgs, response, "Export failed. Please try again.")


@pytest.mark.django_db
def test_U063_BB_10(mocker, media):
    rend = mocker.patch(f"{M}.render", return_value="R")
    request = make_request(None, path="/dl/?async_id=t1", headers=HX)
    cf = _cached(request, other_session=True)
    _status(mocker, request, _result(True, True, str(cf.id)))._check_task_status(
        request, "t1"
    )
    _, tpl, ctx = rend.call_args.args
    assert tpl == "orga/includes/async_download.html#error"
    assert "download_url" not in ctx
