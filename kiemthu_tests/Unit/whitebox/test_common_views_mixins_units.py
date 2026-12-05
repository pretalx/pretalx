from types import SimpleNamespace

import pytest
from django.core.exceptions import ValidationError
from django.http import HttpResponse
from django.test import RequestFactory

from pretalx.common.views import mixins as mixins_module
from pretalx.common.views.mixins import (
    ActionConfirmMixin,
    AsyncFileDownloadMixin,
    AsyncTaskProgressMixin,
    Filterable,
)

pytestmark = pytest.mark.unit


class _DummyFilterable(Filterable):
    def __init__(self, request, *, filters=None, table_class=None, filter_table=None):
        self.request = request
        self.filters = filters
        if table_class is not None:
            self.table_class = table_class
        if filter_table is not None:
            self.filter_table = filter_table


def test_filterable_filterset_returns_none_when_no_filters():
    request = RequestFactory().get("/items/")
    view = _DummyFilterable(request, filters=None)

    assert view.filterset is None


def test_filterable_filterset_builds_table_filterset(monkeypatch):
    captured = {}

    class FakeTableFilterSet:
        def __init__(self, filters, *, data, context, form_id):
            captured["filters"] = filters
            captured["data"] = data
            captured["context"] = context
            captured["form_id"] = form_id

    monkeypatch.setattr(mixins_module, "TableFilterSet", FakeTableFilterSet)
    request = RequestFactory().get("/items/?q=hello")
    view = _DummyFilterable(
        request,
        filters=lambda ctx: ["filter-a"],
        filter_table="CustomTable",
    )

    result = view.filterset

    assert isinstance(result, FakeTableFilterSet)
    assert captured["filters"] == ["filter-a"]
    assert captured["data"] == request.GET
    assert captured["form_id"] == "filter-form-CustomTable"


class _DummyBaseView:
    def get_context_data(self, **kwargs):
        return dict(kwargs)


class _DummyConfirmView(ActionConfirmMixin, _DummyBaseView):
    pass


def test_action_confirm_mixin_action_back_url_branches(monkeypatch):
    rf = RequestFactory()
    view = _DummyConfirmView()

    view.request = rf.get("/events/1/delete/?next=/custom-next/")
    monkeypatch.setattr(mixins_module, "get_next_url", lambda req: "/custom-next/")
    assert view.action_back_url == "/custom-next/"

    monkeypatch.setattr(mixins_module, "get_next_url", lambda req: None)
    view.request = rf.get("/events/1/delete/?back=/from-back/")
    assert view.action_back_url == "/from-back/"

    view.request = rf.get("/events/1/delete/")
    assert view.action_back_url == "/events/1"


def test_action_confirm_mixin_get_context_data_handles_callable_and_static_values(
    monkeypatch,
):
    view = _DummyConfirmView()
    view.request = RequestFactory().get("/events/1/delete/")
    view.action_text = lambda: "Dynamic warning"
    view.action_title = "Static title"
    view.action_object_name = lambda: "Object X"
    monkeypatch.setattr(mixins_module, "get_next_url", lambda req: "/back/")
    monkeypatch.setattr(mixins_module, "back_button", lambda url: f"back:{url}")
    monkeypatch.setattr(
        mixins_module, "Button", lambda *, color, label: (color, label)
    )

    ctx = view.get_context_data(extra="val")

    assert ctx["extra"] == "val"
    assert ctx["action_text"] == "Dynamic warning"
    assert ctx["action_title"] == "Static title"
    assert ctx["action_object_name"] == "Object X"
    assert ctx["submit_buttons_extra"] == ["back:/back/"]
    assert ctx["submit_buttons"] == [
        (view.action_confirm_color, view.action_confirm_label)
    ]


class _DummyAsyncDownloadView(AsyncFileDownloadMixin):
    def get_error_redirect_url(self):
        return "/error-redirect/"

    def get_async_download_filename(self):
        return "export.zip"


def _patch_cached_file_manager(monkeypatch, *, first_result=None, error=None):
    class _FakeQuery:
        def first(self):
            if error is not None:
                raise error
            return first_result

    class _FakeManager:
        def filter(self, **kwargs):
            return _FakeQuery()

    monkeypatch.setattr(
        mixins_module, "CachedFile", SimpleNamespace(objects=_FakeManager())
    )


def test_handle_async_download_serves_valid_cached_file(monkeypatch):
    view = _DummyAsyncDownloadView()
    request = RequestFactory().get("/export/?cached_file=42")
    cached_file = SimpleNamespace(
        file=True,
        allowed_for_session=lambda req, salt: True,
    )
    _patch_cached_file_manager(monkeypatch, first_result=cached_file)
    monkeypatch.setattr(
        view, "_serve_cached_file", lambda req, cf: HttpResponse("served")
    )

    response = view.handle_async_download(request)

    assert response.status_code == 200
    assert response.content == b"served"


@pytest.mark.parametrize(
    ("first_result", "error"),
    (
        (None, ValidationError("bad uuid")),
        (None, ValueError("bad id")),
        (None, None),
        (SimpleNamespace(file=None, allowed_for_session=lambda req, salt: True), None),
        (SimpleNamespace(file=True, allowed_for_session=lambda req, salt: False), None),
    ),
)
def test_handle_async_download_invalid_or_disallowed_cached_file_redirects(
    monkeypatch, first_result, error
):
    view = _DummyAsyncDownloadView()
    request = RequestFactory().get("/export/?cached_file=bad")
    _patch_cached_file_manager(monkeypatch, first_result=first_result, error=error)
    error_calls = []
    monkeypatch.setattr(
        mixins_module.messages, "error", lambda req, msg: error_calls.append(msg)
    )

    response = view.handle_async_download(request)

    assert response.status_code == 302
    assert response.url == "/error-redirect/"
    assert len(error_calls) == 1


def test_handle_async_download_dispatches_to_check_status_and_start(monkeypatch):
    view = _DummyAsyncDownloadView()
    monkeypatch.setattr(
        view, "_check_task_status", lambda req, async_id: f"checked:{async_id}"
    )
    monkeypatch.setattr(view, "start_async_download", lambda req: "started")

    assert (
        view.handle_async_download(RequestFactory().get("/export/?async_id=task-1"))
        == "checked:task-1"
    )
    assert view.handle_async_download(RequestFactory().get("/export/")) == "started"


@pytest.mark.parametrize(
    ("ready", "successful", "task_result", "cf_result", "cf_error", "expected_tpl"),
    (
        (
            True,
            True,
            "cf-1",
            SimpleNamespace(file=True, allowed_for_session=lambda r, s: True),
            None,
            "orga/includes/async_download.html#success",
        ),
        (
            True,
            True,
            None,
            None,
            None,
            "orga/includes/async_download.html#error",
        ),
        (
            True,
            True,
            "bad",
            None,
            ValidationError("invalid"),
            "orga/includes/async_download.html#error",
        ),
        (
            False,
            False,
            None,
            None,
            None,
            "orga/includes/async_download.html#waiting-spinner",
        ),
    ),
)
def test_check_task_status_htmx_branches(
    monkeypatch, ready, successful, task_result, cf_result, cf_error, expected_tpl
):
    view = _DummyAsyncDownloadView()
    request = RequestFactory().get("/export/", HTTP_HX_REQUEST="true")
    monkeypatch.setattr(
        view,
        "_get_async_result",
        lambda async_id: SimpleNamespace(
            ready=lambda: ready,
            successful=lambda: successful,
            result=task_result,
        ),
    )
    _patch_cached_file_manager(monkeypatch, first_result=cf_result, error=cf_error)
    rendered = []
    monkeypatch.setattr(
        mixins_module,
        "render",
        lambda req, tpl, ctx: rendered.append((tpl, ctx)) or HttpResponse(tpl),
    )

    response = view._check_task_status(request, "task-123")

    assert response.status_code == 200
    assert rendered[0][0] == expected_tpl


def test_check_task_status_non_htmx_branches(monkeypatch):
    view = _DummyAsyncDownloadView()
    request = RequestFactory().get("/export/")
    cached_file = SimpleNamespace(
        file=True, allowed_for_session=lambda req, salt: True
    )
    _patch_cached_file_manager(monkeypatch, first_result=cached_file)
    monkeypatch.setattr(
        view, "_serve_cached_file", lambda req, cf: HttpResponse("file-ok")
    )
    monkeypatch.setattr(
        view,
        "_get_async_result",
        lambda async_id: SimpleNamespace(
            ready=lambda: True, successful=lambda: True, result="cf-1"
        ),
    )
    assert view._check_task_status(request, "t1").content == b"file-ok"

    error_calls = []
    monkeypatch.setattr(
        mixins_module.messages, "error", lambda req, msg: error_calls.append(msg)
    )
    monkeypatch.setattr(
        view,
        "_get_async_result",
        lambda async_id: SimpleNamespace(
            ready=lambda: True, successful=lambda: False, result=None
        ),
    )
    resp_err = view._check_task_status(request, "t2")
    assert resp_err.status_code == 302
    assert resp_err.url == "/error-redirect/"
    assert len(error_calls) == 1

    monkeypatch.setattr(
        view,
        "_get_async_result",
        lambda async_id: SimpleNamespace(
            ready=lambda: False, successful=lambda: False, result=None
        ),
    )
    monkeypatch.setattr(
        mixins_module,
        "render",
        lambda req, tpl, ctx: HttpResponse(tpl),
    )
    resp_wait = view._check_task_status(request, "t3")
    assert resp_wait.content == view.get_async_waiting_template().encode()


class _DummyAsyncProgressView(AsyncTaskProgressMixin):
    def get_task_success_url(self, result):
        return f"/success/{result}/"

    def get_task_error_url(self):
        return "/task-error/"


@pytest.mark.parametrize(
    ("successful", "is_htmx_req", "expected_url"),
    (
        (True, True, "/success/done/"),
        (True, False, "/success/done/"),
        (False, True, "/task-error/"),
        (False, False, "/task-error/"),
    ),
)
def test_check_task_progress_ready_branches(
    monkeypatch, successful, is_htmx_req, expected_url
):
    view = _DummyAsyncProgressView()
    headers = {"HTTP_HX_REQUEST": "true"} if is_htmx_req else {}
    request = RequestFactory().get("/progress/?async_id=t1", **headers)
    monkeypatch.setattr(
        view,
        "_get_async_result",
        lambda async_id: SimpleNamespace(
            ready=lambda: True, successful=lambda: successful, result="done"
        ),
    )
    success_calls = []
    error_calls = []
    monkeypatch.setattr(
        view,
        "handle_task_success",
        lambda req, res: success_calls.append(res),
    )
    monkeypatch.setattr(
        mixins_module.messages, "error", lambda req, msg: error_calls.append(msg)
    )
    monkeypatch.setattr(
        mixins_module,
        "htmx_redirect",
        lambda url: HttpResponse(f"htmx:{url}"),
    )

    response = view._check_task_progress(request)

    if is_htmx_req:
        assert response.content == f"htmx:{expected_url}".encode()
    else:
        assert response.status_code == 302
        assert response.url == expected_url
    assert len(success_calls) == (1 if successful else 0)
    assert len(error_calls) == (0 if successful else 1)


@pytest.mark.parametrize(
    ("state", "info", "is_htmx_req", "expected_tpl"),
    (
        (
            "PROGRESS",
            {"progress": 50},
            True,
            "orga/includes/async_progress.html#progress",
        ),
        (
            "PENDING",
            None,
            False,
            "orga/includes/async_task_waiting.html",
        ),
    ),
)
def test_check_task_progress_running_branches(
    monkeypatch, state, info, is_htmx_req, expected_tpl
):
    view = _DummyAsyncProgressView()
    headers = {"HTTP_HX_REQUEST": "true"} if is_htmx_req else {}
    request = RequestFactory().get("/progress/?async_id=t2", **headers)
    monkeypatch.setattr(
        view,
        "_get_async_result",
        lambda async_id: SimpleNamespace(ready=lambda: False, state=state, info=info),
    )
    rendered = []
    monkeypatch.setattr(
        mixins_module,
        "render",
        lambda req, tpl, ctx: rendered.append((tpl, ctx)) or HttpResponse(tpl),
    )

    response = view._check_task_progress(request)

    assert response.content == expected_tpl.encode()
    if state == "PROGRESS":
        assert rendered[0][1]["progress"] == 50
    else:
        assert "progress" not in rendered[0][1]
