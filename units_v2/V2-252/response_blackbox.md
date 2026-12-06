# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-252` (`FetchModeMixin.get_queryset`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/models/managers.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_252_FetchModeMixin_get_queryset.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Settings.FETCH_MODE_RAISE | P1: True (áp dụng qs.fetch_mode(models.FETCH_RAISE)); P2: False (giữ nguyên qs) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-252-BB-01` | Phân hoạch | FETCH_MODE_RAISE: P1 | settings.FETCH_MODE_RAISE = True, lớp cha trả về stub qs | manager.get_queryset() | Gọi qs.fetch_mode(models.FETCH_RAISE) và trả về kết quả từ .fetch_mode | Đúng như kết quả mong đợi | **Pass** |
| `V2-252-BB-02` | Phân hoạch | FETCH_MODE_RAISE: P2 | settings.FETCH_MODE_RAISE = False, lớp cha trả về stub qs | manager.get_queryset() | Không gọi qs.fetch_mode(...), trả về nguyên qs | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_252_FetchModeMixin_get_queryset.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_252_FetchModeMixin_get_queryset.py
"""V2-252 (FetchModeMixin.get_queryset) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): settings.FETCH_MODE_RAISE
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from unittest.mock import MagicMock

from django.db import models

from pretalx.common.models import managers

from pretalx.common.models.managers import FetchModeMixin

def _make_manager(qs):
    class _Base:
        def get_queryset(self):
            return qs

    class _Manager(FetchModeMixin, _Base):
        pass

    return _Manager()

def test_V2_252_BB_01(monkeypatch):
    raised_qs = object()
    qs = MagicMock()
    qs.fetch_mode.return_value = raised_qs
    monkeypatch.setattr(managers.settings, "FETCH_MODE_RAISE", True)

    res = _make_manager(qs).get_queryset()

    assert res is raised_qs
    qs.fetch_mode.assert_called_once_with(models.FETCH_RAISE)

def test_V2_252_BB_02(monkeypatch):
    qs = MagicMock()
    monkeypatch.setattr(managers.settings, "FETCH_MODE_RAISE", False)

    res = _make_manager(qs).get_queryset()

    assert res is qs
    qs.fetch_mode.assert_not_called()
```
