"""V2-296 · clean_cached_files — Bộ test Hộp trắng C2 (100% nhánh)."""

from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.common import signals as common_signals
from pretalx.common.models.file import CachedFile
from pretalx.event import receivers as event_receivers
from pretalx.event.receivers import clean_cached_files


def _setup_stubs(monkeypatch, expired_files):
    fixed_now = datetime(2026, 6, 1, 12, 0, 0, tzinfo=timezone.utc)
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


def test_V2_296_C2_loop_zero_times(monkeypatch):
    """Nhánh C2 #2: L36→thoát hàm (vòng lặp 0 lần)."""
    _setup_stubs(monkeypatch, [])
    assert clean_cached_files(sender=None) is None


def test_V2_296_C2_loop_one_and_two_times(monkeypatch):
    """Nhánh C2 #1: L36→L37 (vòng lặp 1 lần và 2 lần)."""
    cf1 = SimpleNamespace(delete=MagicMock())
    _setup_stubs(monkeypatch, [cf1])
    assert clean_cached_files(sender=None) is None
    cf1.delete.assert_called_once_with()

    cf2, cf3 = SimpleNamespace(delete=MagicMock()), SimpleNamespace(delete=MagicMock())
    _setup_stubs(monkeypatch, [cf2, cf3])
    assert clean_cached_files(sender=None) is None
    cf2.delete.assert_called_once_with()
    cf3.delete.assert_called_once_with()
