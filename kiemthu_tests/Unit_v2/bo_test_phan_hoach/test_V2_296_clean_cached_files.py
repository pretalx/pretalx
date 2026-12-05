# Biến đầu vào được kiểm thử: Tập `CachedFile` hết hạn (`expires < now()`), `sender`
# Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm)
"""V2-296 · clean_cached_files — Bộ test Phân hoạch (Black-box)."""

from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.common import signals as common_signals
from pretalx.common.models.file import CachedFile
from pretalx.event import receivers as event_receivers
from pretalx.event.receivers import clean_cached_files


def _setup_stubs(monkeypatch, expired_files, fixed_now):
    dummy_cache = SimpleNamespace(
        get=lambda key: None,
        set=lambda key, val, timeout=None: None,
        delete=lambda key: None,
    )
    monkeypatch.setattr(common_signals, "cache", dummy_cache)
    monkeypatch.setattr(event_receivers, "now", lambda: fixed_now)
    manager = MagicMock()
    manager.filter.return_value = expired_files
    monkeypatch.setattr(CachedFile, "objects", manager)
    return manager


def test_V2_296_BB_01_no_expired_files(monkeypatch):
    """V2-296-BB-01: 0 CachedFile hết hạn -> không xóa gì, trả về None."""
    fixed_now = datetime(2026, 6, 1, 12, 0, 0, tzinfo=timezone.utc)
    manager = _setup_stubs(monkeypatch, [], fixed_now)

    assert clean_cached_files(sender=None) is None
    manager.filter.assert_called_once_with(expires__lt=fixed_now)


def test_V2_296_BB_02_multiple_expired_files(monkeypatch):
    """V2-296-BB-02: nhiều CachedFile hết hạn -> gọi delete() cho từng file."""
    fixed_now = datetime(2026, 6, 1, 12, 0, 0, tzinfo=timezone.utc)
    cf1, cf2 = SimpleNamespace(delete=MagicMock()), SimpleNamespace(delete=MagicMock())
    manager = _setup_stubs(monkeypatch, [cf1, cf2], fixed_now)

    assert clean_cached_files(sender=None) is None
    manager.filter.assert_called_once_with(expires__lt=fixed_now)
    cf1.delete.assert_called_once_with()
    cf2.delete.assert_called_once_with()
