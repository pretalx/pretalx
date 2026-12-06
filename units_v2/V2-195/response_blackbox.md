# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-195` (`ReviewCountFilter.filter`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/interfaces/filters.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_195_ReviewCountFilter_filter.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Cận dưới số lượt đánh giá (low trong value) | Số nguyên (bước nhảy 1) | 2 | 0 (không thể < 0, không lọc cận dưới), 1 (bắt đầu lọc cận dưới) |
| Cận trên số lượt đánh giá (high trong value) | Số nguyên (bước nhảy 1) | 5 | 0 (không thể < 0), 9 (max_count - 1), 10 (max_count), 11 (max_count + 1) với self.max_count = 10 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Tập dữ liệu đầu vào (qs), Cặp giá trị khoảng truyền vào (value), Ngưỡng tối đa của bộ lọc (self.max_count).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tập dữ liệu đầu vào (qs) | P1: Đối tượng QuerySet hỗ trợ phương thức filter | — |
| Cặp giá trị khoảng truyền vào (value) | P1: Bộ gồm đúng 2 phần tử (low và high) | P2: Không phải kiểu lặp được (vd None → TypeError); P3: Số phần tử khác 2 (vd 1 phần tử → ValueError) |
| Cận dưới số lượt đánh giá (low trong value) | P1: Số nguyên dương (≥ 1 → lọc review_count__gte=low); P2: Bằng 0 hoặc None (không lọc cận dưới) | — |
| Cận trên số lượt đánh giá (high trong value) | P1: Khác None và nhỏ hơn self.max_count (lọc review_count__lte=high); P2: Bằng None (không lọc cận trên); P3: Lớn hơn hoặc bằng self.max_count (không lọc cận trên) | — |
| Ngưỡng tối đa của bộ lọc (self.max_count) | P1: Số nguyên dương làm ngưỡng trên (vd 10) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-195-BB-01` | Phân hoạch | value: P1; low: P1; high: P1 | self.max_count = 10, stub qs | filter(qs, (2, 7)) | Gọi qs.filter(review_count__gte=2) rồi .filter(review_count__lte=7) và trả về qs kết quả | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-02` | Phân hoạch | value: P1; low: P1; high: P2 | self.max_count = 10, stub qs | filter(qs, (3, None)) | Chỉ gọi qs.filter(review_count__gte=3) | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-03` | Phân hoạch | value: P1; low: P2; high: P1 | self.max_count = 10, stub qs | filter(qs, (None, 5)) | Chỉ gọi qs.filter(review_count__lte=5) | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-04` | Phân hoạch | value: P1; low: P2; high: P3 | self.max_count = 10, stub qs | filter(qs, (0, 15)) | Không gọi qs.filter(...), trả về nguyên qs | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-05` | Phân hoạch | value: P2 | self.max_count = 10, stub qs | filter(qs, None) | Phát sinh TypeError khi unpack value | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-06` | Phân hoạch | value: P3 | self.max_count = 10, stub qs | filter(qs, (1,)) | Phát sinh ValueError khi unpack value | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-07` | Biên | low = 0 (biên falsy của low) | self.max_count = 10, stub qs | filter(qs, (0, None)) | Không gọi qs.filter, trả về nguyên qs | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-08` | Cận biên | low = 1 (0 + 1, cận biên truthy của low) | self.max_count = 10, stub qs | filter(qs, (1, None)) | Gọi qs.filter(review_count__gte=1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-09` | Biên | high = 0 (biên dưới hợp lệ, 0 < max_count) | self.max_count = 10, stub qs | filter(qs, (None, 0)) | Gọi qs.filter(review_count__lte=0) | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-10` | Cận biên | high = 9 (max_count - 1) | self.max_count = 10, stub qs | filter(qs, (None, 9)) | Gọi qs.filter(review_count__lte=9) | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-11` | Biên | high = 10 (max_count) | self.max_count = 10, stub qs | filter(qs, (None, 10)) | Không gọi qs.filter, trả về nguyên qs | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-12` | Cận biên | high = 11 (max_count + 1) | self.max_count = 10, stub qs | filter(qs, (None, 11)) | Không gọi qs.filter, trả về nguyên qs | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_195_ReviewCountFilter_filter.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_195_ReviewCountFilter_filter.py
"""V2-195 (ReviewCountFilter.filter) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): low (phần tử 1 của value), high (phần tử 2 của value so với self.max_count)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): qs, value, self.max_count
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.submission.interfaces.filters import ReviewCountFilter

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

class _StubQS:
    def __init__(self):
        self.calls = []

    def filter(self, **kwargs):
        self.calls.append(kwargs)
        return self

def test_V2_195_BB_01():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (2, 7))
    assert res is qs
    assert qs.calls == [{"review_count__gte": 2}, {"review_count__lte": 7}]

def test_V2_195_BB_02():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (3, None))
    assert res is qs
    assert qs.calls == [{"review_count__gte": 3}]

def test_V2_195_BB_03():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (None, 5))
    assert res is qs
    assert qs.calls == [{"review_count__lte": 5}]

def test_V2_195_BB_04():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (0, 15))
    assert res is qs
    assert qs.calls == []

def test_V2_195_BB_05():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    with pytest.raises(TypeError):
        ReviewCountFilter.filter(flt, qs, None)

def test_V2_195_BB_06():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    with pytest.raises(ValueError):
        ReviewCountFilter.filter(flt, qs, (1,))

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_195_BB_07():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (0, None))
    assert res is qs
    assert qs.calls == []

def test_V2_195_BB_08():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (1, None))
    assert res is qs
    assert qs.calls == [{"review_count__gte": 1}]

def test_V2_195_BB_09():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (None, 0))
    assert res is qs
    assert qs.calls == [{"review_count__lte": 0}]

def test_V2_195_BB_10():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (None, 9))
    assert res is qs
    assert qs.calls == [{"review_count__lte": 9}]

def test_V2_195_BB_11():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (None, 10))
    assert res is qs
    assert qs.calls == []

def test_V2_195_BB_12():
    flt = SimpleNamespace(max_count=10)
    qs = _StubQS()
    res = ReviewCountFilter.filter(flt, qs, (None, 11))
    assert res is qs
    assert qs.calls == []
```
