"""V2-296 (clean_cached_files) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Tập CachedFile hết hạn (expires < now()), Tập `CachedFile` hết hạn (`expires < now()`)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): sender
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import MagicMock
from pretalx.common import signals as common_signals
from pretalx.common.models.file import CachedFile
from pretalx.event import receivers as event_receivers
from pretalx.event.receivers import clean_cached_files

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _setup_stubs_bva(monkeypatch, expired_files):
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
    manager = _setup_stubs_bva(monkeypatch, [])
    assert clean_cached_files(sender=None) is None
    manager.filter.assert_called_once()

def test_V2_296_BB_04_near_boundary_one_file(monkeypatch):
    """V2-296-BB-04 (Cận biên): 1 tệp hết hạn."""
    cf1 = SimpleNamespace(delete=MagicMock())
    _setup_stubs_bva(monkeypatch, [cf1])
    assert clean_cached_files(sender=None) is None
    cf1.delete.assert_called_once_with()

def test_V2_296_BB_05_near_boundary_two_files(monkeypatch):
    """V2-296-BB-05 (Cận biên): 2 tệp hết hạn."""
    cf1 = SimpleNamespace(delete=MagicMock())
    cf2 = SimpleNamespace(delete=MagicMock())
    _setup_stubs_bva(monkeypatch, [cf1, cf2])
    assert clean_cached_files(sender=None) is None
    cf1.delete.assert_called_once_with()
    cf2.delete.assert_called_once_with()
