# U164 (AsyncTaskProgressMixin._check_task_progress) — Bộ test Phân hoạch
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


def test_U164_BB_01(mocker):
    msgs = mocker.patch(f"{M}.messages")
    request = make_request(None, path="/?async_id=t1")
    view = _status(mocker, request, _result(True, True, 42), _Progress)
    response = view._check_task_progress(request)
    msgs.success.assert_called_once_with(request, "The task has been completed.")
    assert (response.status_code, response.url) == (302, "/ok/")


def test_U164_BB_02(mocker):
    msgs = mocker.patch(f"{M}.messages")
    request = make_request(None, path="/?async_id=t1", headers=HX)
    view = _status(mocker, request, _result(True, False), _Progress)
    response = view._check_task_progress(request)
    msgs.error.assert_called_once_with(request, "An error occurred. Please try again.")
    assert response.status_code == 286
    assert response["HX-Redirect"] == ERR


@pytest.mark.parametrize(
    "state, info, headers, tpl, extra",
    [
        ("PROGRESS", {"current": 3, "total": 10}, HX,
         "orga/includes/async_progress.html#progress", {"current": 3, "total": 10}),
        ("PROGRESS", "text", None, "orga/includes/async_task_waiting.html", {}),
        ("PENDING", None, None, "orga/includes/async_task_waiting.html", {}),
    ],
    ids=["U164-BB-03", "U164-BB-04", "U164-BB-05"],
)
def test_check_task_progress_running(state, info, headers, tpl, extra, mocker):
    rend = mocker.patch(f"{M}.render", return_value="R")
    request = make_request(None, path="/?async_id=t1", headers=headers)
    res = _result(False, state=state, info=info)
    _status(mocker, request, res, _Progress)._check_task_progress(request)
    _, used_tpl, ctx = rend.call_args.args
    assert used_tpl == tpl
    assert ctx == {
        "async_id": "t1",
        "back_url": ERR,
        "async_task_title": "Processing",
        **extra,
    }
