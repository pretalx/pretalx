# U164 (AsyncTaskProgressMixin._check_task_progress) — Bộ test Hộp trắng (C2)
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
