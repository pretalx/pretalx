# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-031` (`JSONSerializer.format_value`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/tables/export.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_031_JSONSerializer_format_value.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số phần tử của tập hợp đầu vào (value) | Số lượng phần tử (bước nhảy 1) | 3 phần tử | 0, 1 phần tử (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Ngôn ngữ định dạng (self.locale).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Giá trị đầu vào (value) | P1: LazyI18nString; P2: tập hợp (list, tuple, set); P3: ngày giờ (datetime); P4: ngày hoặc giờ (date, time); P5: số thập phân (Decimal); P6: kiểu JSON cơ bản (None, bool, int, float, str, dict); P7: đối tượng kiểu khác | — |
| Ngôn ngữ định dạng (self.locale) | P1: có mã ngôn ngữ (vd 'en'); P2: rỗng hoặc None | — |

## 3. Bảng Test Case Hộp đen hợp nhất (17 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-031-BB-01` | Phân hoạch | value: P1; self.locale: P1 | self.locale = 'en' | LazyI18nString({'en': 'Hello'}) | Chuỗi 'Hello' (type is str) | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-02` | Phân hoạch | value: P1; self.locale: P2 | self.locale = None | s = LazyI18nString({'en': 'Hello'}) | Chính đối tượng s (LazyI18nString) | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-03` | Phân hoạch | value: P2 (tuple) | self.locale = None | (Decimal('1.50'), dt.date(2026, 6, 1)) | ['1.50', '2026-06-01'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-04` | Phân hoạch | value: P3 (dt.datetime) | _localize_datetime trả về datetime đã localize | dt.datetime(2026, 6, 1, 10, 30, 0, tzinfo=dt.UTC) | Chuỗi ISO từ _localize_datetime(value).isoformat() | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-05` | Phân hoạch | value: P4 (dt.date, dt.time) | — | dt.date(2026, 6, 1) và dt.time(14, 5, 0) | '2026-06-01' và '14:05:00' | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-06` | Phân hoạch | value: P5 (Decimal) | — | Decimal('12.34') | '12.34' | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-07a` | Phân hoạch | value: P6 (None) | — | None | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-07b` | Phân hoạch | value: P6 (bool) | — | True | Trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-07c` | Phân hoạch | value: P6 (int) | — | 42 | Trả về 42 | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-07d` | Phân hoạch | value: P6 (float) | — | 3.14 | Trả về 3.14 | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-07e` | Phân hoạch | value: P6 (str) | — | 'abc' | Trả về 'abc' | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-07f` | Phân hoạch | value: P6 (dict) | — | {'k': 1} | Trả về {'k': 1} | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-08` | Phân hoạch | value: P7 (đối tượng tùy ý) | class Obj: __str__ -> 'custom' | Obj() | 'custom' | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-09` | Biên | len(list) = 0 ([]) | self.locale = None | [] | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-10` | Cận biên | len(list) = 1 ([Decimal('0.01')]) | self.locale = None | [Decimal('0.01')] | ['0.01'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-11` | Biên | len(set) = 0 (set()) | self.locale = None | set() | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-12` | Cận biên | len(set) = 1 ({1}) | self.locale = None | {1} | [1] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_031_JSONSerializer_format_value.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_031_JSONSerializer_format_value.py
"""V2-031 (JSONSerializer.format_value) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): value
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.locale
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from decimal import Decimal
import pytest
from i18nfield.strings import LazyI18nString
from pretalx.common.tables import export as export_mod
from pretalx.common.tables.export import JSONSerializer

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

class _StubSerializer(JSONSerializer):
    def __init__(self, locale=None):
        self.locale = locale

def test_V2_031_BB_01_lazy_i18n_with_locale():
    s = _StubSerializer(locale="en")
    val = LazyI18nString({"en": "Hello"})
    res = s.format_value(val)
    assert type(res) is str
    assert res == "Hello"

def test_V2_031_BB_02_lazy_i18n_without_locale():
    s = _StubSerializer(locale=None)
    val = LazyI18nString({"en": "Hello"})
    res = s.format_value(val)
    assert res is val

def test_V2_031_BB_03_tuple_recursive():
    s = _StubSerializer()
    res = s.format_value((Decimal("1.50"), dt.date(2026, 6, 1)))
    assert res == ["1.50", "2026-06-01"]

def test_V2_031_BB_04_datetime_localized(monkeypatch):
    s = _StubSerializer()
    val = dt.datetime(2026, 6, 1, 10, 30, 0, tzinfo=dt.UTC)
    monkeypatch.setattr(export_mod, "_localize_datetime", lambda d: d)
    assert s.format_value(val) == "2026-06-01T10:30:00+00:00"

def test_V2_031_BB_05_date_and_time():
    s = _StubSerializer()
    assert s.format_value(dt.date(2026, 6, 1)) == "2026-06-01"
    assert s.format_value(dt.time(14, 5, 0)) == "14:05:00"

def test_V2_031_BB_06_decimal():
    s = _StubSerializer()
    assert s.format_value(Decimal("12.34")) == "12.34"

@pytest.mark.parametrize(
    "val",
    [None, True, 42, 3.14, "abc", {"k": 1}],
    ids=[
        "V2-031-BB-07a",
        "V2-031-BB-07b",
        "V2-031-BB-07c",
        "V2-031-BB-07d",
        "V2-031-BB-07e",
        "V2-031-BB-07f",
    ],
)
def test_V2_031_BB_07_json_primitives(val):
    s = _StubSerializer()
    assert s.format_value(val) == val

def test_V2_031_BB_08_custom_object_fallback():
    class _Obj:
        def __str__(self):
            return "custom"

    s = _StubSerializer()
    assert s.format_value(_Obj()) == "custom"

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_031_BB_09_empty_list():
    assert _StubSerializer().format_value([]) == []

def test_V2_031_BB_10_single_item_list():
    assert _StubSerializer().format_value([Decimal("0.01")]) == ["0.01"]

def test_V2_031_BB_11_empty_set():
    assert _StubSerializer().format_value(set()) == []

def test_V2_031_BB_12_single_item_set():
    assert _StubSerializer().format_value({1}) == [1]
```
