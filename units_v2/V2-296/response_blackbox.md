# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-296` (`clean_cached_files`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/receivers.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_296_clean_cached_files.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số tệp tạm hết hạn (CachedFile) | Số lượng phần tử (bước nhảy 1) | 2 tệp | 0 (biên dưới, không thể < 0), 1 (cận biên dưới), 2 (cận biên trên của 1) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Đối tượng gửi tín hiệu (sender).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số tệp tạm hết hạn (CachedFile) | P1: Không có tệp hết hạn (0 tệp, không xóa); P2: Có từ 1 tệp hết hạn trở lên (xóa từng tệp) | không có |
| Đối tượng gửi tín hiệu (sender) | P1: Giá trị rỗng (None) hoặc đối tượng bất kỳ | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-296-BB-01` | Phân hoạch | CachedFile hết hạn: P1; sender: P1 | Cố định now() = 2026-06-01 12:00:00 UTC; CachedFile.objects.filter(expires__lt=fixed_now) trả về []; cache không khóa | clean_cached_files(sender=None) | Trả về None; filter được gọi với expires__lt=fixed_now; không gọi delete() | Đúng như kết quả mong đợi | **Pass** |
| `V2-296-BB-02` | Phân hoạch | CachedFile hết hạn: P2; sender: P1 | Cố định now() = 2026-06-01 12:00:00 UTC; CachedFile.objects.filter(expires__lt=fixed_now) trả về [cf1, cf2]; cache không khóa | clean_cached_files(sender=None) | Trả về None; cf1.delete() và cf2.delete() đều được gọi đúng 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-296-BB-03` | Biên | số CachedFile hết hạn = 0 (biên dưới, không thể < 0) | CachedFile.objects.filter(expires__lt=fixed_now) trả về [] | clean_cached_files(sender=None) | Không gọi delete(), trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-296-BB-04` | Cận biên | số CachedFile hết hạn = 1 (cận biên dưới) | CachedFile.objects.filter(expires__lt=fixed_now) trả về [cf1] | clean_cached_files(sender=None) | Gọi cf1.delete() đúng 1 lần, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-296-BB-05` | Cận biên | số CachedFile hết hạn = 2 (cận biên trên của 1) | CachedFile.objects.filter(expires__lt=fixed_now) trả về [cf1, cf2] | clean_cached_files(sender=None) | Gọi cf1.delete() và cf2.delete() mỗi cái 1 lần, trả về None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_296_clean_cached_files.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_296_clean_cached_files.py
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
```
