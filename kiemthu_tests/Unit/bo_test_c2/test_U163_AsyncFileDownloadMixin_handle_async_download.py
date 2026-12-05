# U163 (AsyncFileDownloadMixin.handle_async_download) — Bộ test Hộp trắng (C2)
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
