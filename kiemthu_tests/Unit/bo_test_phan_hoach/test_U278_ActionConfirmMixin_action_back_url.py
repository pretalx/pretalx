# U278 (ActionConfirmMixin.action_back_url) — Bộ test Phân hoạch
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


@pytest.mark.parametrize(
    "path, expected",
    [
        # Bảng ghi '/orga/x/'; get_next_url giữ lại tham số còn lại (xem SAI_BANG.md)
        ("/orga/x/5/delete/?next=/orga/x/&back=/orga/y/", "/orga/x/?back=%2Forga%2Fy%2F"),
        # [NGHI LỖI] trong bảng: back không kiểm tra host; kỳ vọng bảng = trả back
        ("/orga/x/5/delete/?next=https://evil.com/&back=https://evil.com/x", "https://evil.com/x"),
        ("/orga/x/5/delete/?next=/orga/x/", "/orga/x/"),
        ("/orga/event/democon/talks/5/delete/", "/orga/event/democon/talks/5"),
        ("/", ""),
    ],
    ids=["U278-BB-01", "U278-BB-02", "U278-BB-03", "U278-BB-04", "U278-BB-05"],
)
def test_action_back_url(path, expected):
    view = make_view(_Confirm, make_request(None, path=path))
    assert view.action_back_url == expected
