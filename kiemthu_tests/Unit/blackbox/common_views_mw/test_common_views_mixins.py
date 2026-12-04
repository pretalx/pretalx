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


# ---------- Filterable.filterset (U348) ----------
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


# ---------- ActionConfirmMixin.action_back_url (U278) ----------
class _Confirm(ActionConfirmMixin, ContextMixin):
    pass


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


# ---------- ActionConfirmMixin.get_context_data (U279) ----------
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


# ---------- AsyncFileDownloadMixin (U163, U063) ----------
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


# ---------- AsyncTaskProgressMixin._check_task_progress (U164) ----------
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
