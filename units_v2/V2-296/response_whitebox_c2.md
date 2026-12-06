# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-296` (`clean_cached_files`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/receivers.py` (dòng 33–37)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_296_clean_cached_files.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-296-WB-01 | `START → 1 → 2 → 3 → 2 → EXIT` | L36→L37 (lặp); L36→thoát hàm (thoát vòng lặp) |
| P2 | V2-296-WB-02 | `START → 1 → 2 → EXIT` | L36→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-296-WB-01 | P1 | `test_V2_296_C2_loop_one_and_two_times` | cf1 = SimpleNamespace(delete=MagicMock()); _setup_stubs(monkeypatch, [cf1]); cf2, cf3 = (SimpleNamespace(delete=MagicMock()), SimpleNamespace(delete=MagicMock())) (+1 thiết lập) | assert clean_cached_files(sender=None) is None; cf1.delete.assert_called_once_with(); cf2.delete.assert_called_once_with() (+1 assert) | L36→L37 (lặp); L36→thoát hàm (thoát vòng lặp) | Pass |
| V2-296-WB-02 | P2 | `test_V2_296_C2_loop_zero_times` | _setup_stubs(monkeypatch, []) | assert clean_cached_files(sender=None) is None | L36→thoát hàm (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_296_clean_cached_files.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_296_clean_cached_files.py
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
```
