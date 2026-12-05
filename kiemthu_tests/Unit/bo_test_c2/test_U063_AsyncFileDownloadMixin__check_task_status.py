# U063 (AsyncFileDownloadMixin._check_task_status) — Bộ test Hộp trắng (C2)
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

class _DummyBaseView:
    def get_context_data(self, **kwargs):
        return dict(kwargs)

class _DummyConfirmView(ActionConfirmMixin, _DummyBaseView):
    pass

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

class _DummyAsyncProgressView(AsyncTaskProgressMixin):
    def get_task_success_url(self, result):
        return f"/success/{result}/"

    def get_task_error_url(self):
        return "/task-error/"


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
