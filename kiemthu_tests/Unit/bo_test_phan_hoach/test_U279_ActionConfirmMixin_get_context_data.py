# U279 (ActionConfirmMixin.get_context_data) — Bộ test Phân hoạch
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


def test_U279_BB_01():
    class V(_Confirm):
        action_object_name = "Talk X"

    ctx = make_view(V, make_request(None, path="/a/b/")).get_context_data()
    assert ctx["action_text"] == phrases.base.delete_warning
    assert ctx["action_title"] == phrases.base.delete_confirm_heading
    assert ctx["action_object_name"] == "Talk X"
    btn = ctx["submit_buttons"][0]
    assert (btn.color, btn.label) == ("danger", phrases.base.delete_button)
    assert ctx["submit_buttons_extra"][0].label == phrases.base.back_button


def test_U279_BB_02():
    class V(_Confirm):
        action_confirm_color = "success"
        action_confirm_label = "Confirm"

        def action_title(self):
            return "Huỷ talk X"

    ctx = make_view(V, make_request(None, path="/a/b/")).get_context_data(foo=1)
    assert ctx["action_title"] == "Huỷ talk X"
    assert (ctx["submit_buttons"][0].color, ctx["submit_buttons"][0].label) == (
        "success",
        "Confirm",
    )
    assert ctx["foo"] == 1


def test_U279_BB_03():
    ctx = make_view(_Confirm, make_request(None, path="/a/b/")).get_context_data()
    assert ctx["action_object_name"] is None
    assert ctx["submit_buttons"][0].color == "danger"
