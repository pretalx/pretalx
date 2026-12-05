# V2-284 (AsyncFileDownloadMixin.start_async_download) — Bộ test Hộp trắng (C2)
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
import pretalx.common.views.mixins as mixins_mod
from pretalx.common.views.mixins import AsyncFileDownloadMixin

pytestmark = pytest.mark.unit


def _setup(monkeypatch):
    fixed_now = datetime(2026, 5, 1, 0, 0, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(mixins_mod, "now", lambda: fixed_now)
    cf = SimpleNamespace(
        bind_to_session=MagicMock(),
        save=MagicMock(),
        refresh_from_db=MagicMock(),
    )
    monkeypatch.setattr(mixins_mod, "CachedFile", MagicMock(return_value=cf))
    served = object()
    view = SimpleNamespace(
        async_download_expiry=timedelta(minutes=10),
        async_download_salt="s",
        get_async_download_filename=lambda: "f.txt",
        get_async_download_content_type=lambda: "text/plain",
        start_async_task=MagicMock(return_value=SimpleNamespace(id="abc")),
        _serve_cached_file=MagicMock(return_value=served),
    )
    req = SimpleNamespace(path="/download/")
    return view, req, cf, served


def test_c2_branch_eager_true(monkeypatch, settings):
    # Phủ nhánh L578→L579 (Đúng)
    settings.CELERY_TASK_ALWAYS_EAGER = True
    view, req, cf, served = _setup(monkeypatch)

    result = AsyncFileDownloadMixin.start_async_download(view, req)

    cf.refresh_from_db.assert_called_once_with()
    view._serve_cached_file.assert_called_once_with(req, cf)
    assert result is served


def test_c2_branch_eager_false(monkeypatch, settings):
    # Phủ nhánh L578→L582 (Sai)
    settings.CELERY_TASK_ALWAYS_EAGER = False
    view, req, cf, _ = _setup(monkeypatch)

    response = AsyncFileDownloadMixin.start_async_download(view, req)

    cf.refresh_from_db.assert_not_called()
    view._serve_cached_file.assert_not_called()
    assert response.status_code == 302
    assert response["Location"] == "/download/?async_id=abc"
