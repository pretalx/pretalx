"""V2-067 (task_export_schedule_html) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event_id, cached_file_id
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from contextlib import nullcontext

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.agenda import html_export as html_export_mod

from pretalx.agenda import tasks as tasks_mod

from pretalx.agenda.tasks import task_export_schedule_html

from pretalx.common.models.file import CachedFile

from pretalx.event.models import Event

pytestmark = pytest.mark.unit

def _patch_deps(monkeypatch, *, event=None, cached_file=None, zip_path=None):
    monkeypatch.setattr(tasks_mod, "scopes_disabled", lambda: nullcontext())
    monkeypatch.setattr(tasks_mod, "scope", lambda **kw: nullcontext())

    fake_event_qs = SimpleNamespace(
        prefetch_related=lambda *a, **kw: SimpleNamespace(
            filter=lambda **fkw: SimpleNamespace(first=lambda: event)
        )
    )
    monkeypatch.setattr(Event, "objects", fake_event_qs)

    fake_cf_qs = SimpleNamespace(
        filter=lambda **fkw: SimpleNamespace(first=lambda: cached_file)
    )
    monkeypatch.setattr(CachedFile, "objects", fake_cf_qs)

    export_mock = MagicMock()
    monkeypatch.setattr(html_export_mod, "export_event_html", export_mock)
    monkeypatch.setattr(html_export_mod, "get_export_zip_path", lambda ev: zip_path)

    logger_mock = MagicMock()
    monkeypatch.setattr(tasks_mod, "LOGGER", logger_mock)
    return export_mock, logger_mock

def test_v2_067_bb_01_event_not_found(monkeypatch):
    export_mock, logger_mock = _patch_deps(monkeypatch, event=None)

    result = task_export_schedule_html(event_id=999, cached_file_id=None)

    assert result is None
    logger_mock.error.assert_called_once()
    export_mock.assert_not_called()

def test_v2_067_bb_02_event_has_no_schedule(monkeypatch):
    event = SimpleNamespace(slug="demo", current_schedule=None)
    export_mock, logger_mock = _patch_deps(monkeypatch, event=event)

    result = task_export_schedule_html(event_id=1, cached_file_id=None)

    assert result is None
    logger_mock.error.assert_called_once()
    export_mock.assert_not_called()

def test_v2_067_bb_03_cached_file_id_not_found(monkeypatch):
    event = SimpleNamespace(slug="demo", current_schedule=object())
    export_mock, logger_mock = _patch_deps(monkeypatch, event=event, cached_file=None)

    result = task_export_schedule_html(event_id=1, cached_file_id="cf-missing")

    assert result is None
    logger_mock.error.assert_called_once()
    export_mock.assert_not_called()

def test_v2_067_bb_04_no_cached_file_exports_html(monkeypatch):
    event = SimpleNamespace(slug="demo", current_schedule=object())
    export_mock, _ = _patch_deps(monkeypatch, event=event, cached_file=None)

    result = task_export_schedule_html(event_id=1, cached_file_id=None)

    assert result is None
    export_mock.assert_called_once_with(event, as_zip=True)

def test_v2_067_bb_05_cached_file_saved_and_zip_unlinked(monkeypatch, tmp_path):
    event = SimpleNamespace(slug="demo", current_schedule=object())
    zip_path = tmp_path / "export.zip"
    zip_path.write_bytes(b"PK\x03\x04fake")
    saved = []
    cached_file = SimpleNamespace(
        filename="schedule.zip",
        file=SimpleNamespace(save=lambda name, file_obj: saved.append((name, file_obj.read()))),
    )
    export_mock, _ = _patch_deps(
        monkeypatch, event=event, cached_file=cached_file, zip_path=zip_path
    )

    result = task_export_schedule_html(event_id=1, cached_file_id="cf-1")

    assert result == "cf-1"
    export_mock.assert_called_once_with(event, as_zip=True)
    assert saved == [("schedule.zip", b"PK\x03\x04fake")]
    assert not zip_path.exists()

def test_v2_067_bb_06_zip_missing_logs_exception_returns_none(monkeypatch, tmp_path):
    event = SimpleNamespace(slug="demo", current_schedule=object())
    zip_path = tmp_path / "missing.zip"
    cached_file = SimpleNamespace(
        filename="schedule.zip",
        file=SimpleNamespace(save=MagicMock()),
    )
    _, logger_mock = _patch_deps(
        monkeypatch, event=event, cached_file=cached_file, zip_path=zip_path
    )

    result = task_export_schedule_html(event_id=1, cached_file_id="cf-1")

    assert result is None
    logger_mock.exception.assert_called_once()
    cached_file.file.save.assert_not_called()
