"""V2-284 (AsyncFileDownloadMixin.start_async_download) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): settings.CELERY_TASK_ALWAYS_EAGER, request.path
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from datetime import datetime, timedelta, timezone

from types import SimpleNamespace

from unittest.mock import MagicMock

import pretalx.common.views.mixins as mixins_mod

from pretalx.common.views.mixins import AsyncFileDownloadMixin

def _make_stub_cached_file():
    created = []

    class FakeCachedFile:
        def __init__(self, *, expires, filename, content_type):
            self.expires = expires
            self.filename = filename
            self.content_type = content_type
            self.bind_to_session = MagicMock()
            self.save = MagicMock()
            self.refresh_from_db = MagicMock()
            created.append(self)

    return FakeCachedFile, created

def test_V2_284_BB_01_eager_mode_serves_file_immediately(monkeypatch, settings):
    settings.CELERY_TASK_ALWAYS_EAGER = True
    fixed_now = datetime(2026, 1, 1, 12, 0, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(mixins_mod, "now", lambda: fixed_now)

    FakeCachedFile, created = _make_stub_cached_file()
    monkeypatch.setattr(mixins_mod, "CachedFile", FakeCachedFile)

    served_response = object()
    serve_mock = MagicMock(return_value=served_response)
    start_task_mock = MagicMock(return_value=SimpleNamespace(id="task-1"))
    view = SimpleNamespace(
        async_download_expiry=timedelta(hours=1),
        async_download_salt="salt-1",
        get_async_download_filename=lambda: "report.csv",
        get_async_download_content_type=lambda: "text/csv",
        start_async_task=start_task_mock,
        _serve_cached_file=serve_mock,
    )
    req = SimpleNamespace(path="/orga/export/")

    result = AsyncFileDownloadMixin.start_async_download(view, req)

    assert len(created) == 1
    cf = created[0]
    assert cf.expires == fixed_now + timedelta(hours=1)
    assert cf.filename == "report.csv"
    assert cf.content_type == "text/csv"
    cf.bind_to_session.assert_called_once_with(req, "salt-1")
    cf.save.assert_called_once_with()
    start_task_mock.assert_called_once_with(cf)
    cf.refresh_from_db.assert_called_once_with()
    serve_mock.assert_called_once_with(req, cf)
    assert result is served_response

def test_V2_284_BB_02_async_mode_redirects_with_async_id(monkeypatch, settings):
    settings.CELERY_TASK_ALWAYS_EAGER = False
    fixed_now = datetime(2026, 1, 1, 12, 0, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(mixins_mod, "now", lambda: fixed_now)

    FakeCachedFile, created = _make_stub_cached_file()
    monkeypatch.setattr(mixins_mod, "CachedFile", FakeCachedFile)

    serve_mock = MagicMock()
    start_task_mock = MagicMock(return_value=SimpleNamespace(id="task-42"))
    view = SimpleNamespace(
        async_download_expiry=timedelta(minutes=30),
        async_download_salt="salt-2",
        get_async_download_filename=lambda: "data.zip",
        get_async_download_content_type=lambda: "application/zip",
        start_async_task=start_task_mock,
        _serve_cached_file=serve_mock,
    )
    req = SimpleNamespace(path="/orga/export/")

    response = AsyncFileDownloadMixin.start_async_download(view, req)

    cf = created[0]
    cf.bind_to_session.assert_called_once_with(req, "salt-2")
    cf.save.assert_called_once_with()
    start_task_mock.assert_called_once_with(cf)
    cf.refresh_from_db.assert_not_called()
    serve_mock.assert_not_called()
    assert response.status_code == 302
    assert response["Location"] == "/orga/export/?async_id=task-42"
