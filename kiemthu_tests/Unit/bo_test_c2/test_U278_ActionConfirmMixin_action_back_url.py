# U278 (ActionConfirmMixin.action_back_url) — Bộ test Hộp trắng (C2)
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
