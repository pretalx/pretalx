# Biến đầu vào được kiểm thử: Tập `CachedFile` hết hạn (`expires < now()`)
# Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm)
"""V2-296 · clean_cached_files — Bộ test Giá trị biên & Cận biên (BVA)."""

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
    return manager


def test_V2_296_BB_03_boundary_zero_files(monkeypatch):
    """V2-296-BB-03 (Biên): 0 tệp hết hạn."""
    manager = _setup_stubs(monkeypatch, [])
    assert clean_cached_files(sender=None) is None
    manager.filter.assert_called_once()


def test_V2_296_BB_04_near_boundary_one_file(monkeypatch):
    """V2-296-BB-04 (Cận biên): 1 tệp hết hạn."""
    cf1 = SimpleNamespace(delete=MagicMock())
    _setup_stubs(monkeypatch, [cf1])
    assert clean_cached_files(sender=None) is None
    cf1.delete.assert_called_once_with()


def test_V2_296_BB_05_near_boundary_two_files(monkeypatch):
    """V2-296-BB-05 (Cận biên): 2 tệp hết hạn."""
    cf1 = SimpleNamespace(delete=MagicMock())
    cf2 = SimpleNamespace(delete=MagicMock())
    _setup_stubs(monkeypatch, [cf1, cf2])
    assert clean_cached_files(sender=None) is None
    cf1.delete.assert_called_once_with()
    cf2.delete.assert_called_once_with()
