# V2-031 · `JSONSerializer.format_value` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/export.py` (dòng 169–182)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_031_JSONSerializer_format_value.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``value``, ``self.locale``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``value``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `value` | P1: `LazyI18nString`; P2: tập hợp (`list`/`tuple`/`set`); P3: `dt.datetime`; P4: `dt.date` / `dt.time`; P5: `Decimal`; P6: kiểu JSON nguyên thủy (`None`, `bool`, `int`, `float`, `str`, `dict`); P7: đối tượng kiểu khác | — | số phần tử của `list`/`tuple`/`set`: `0`, `1` |
| `self.locale` | P1: truthy (vd. `"en"`); P2: falsy (`None` / `""`) | — | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-031-BB-01 | `value`: P1; `self.locale`: P1 | `self.locale = "en"` | `LazyI18nString({"en": "Hello"})` | Chuỗi `"Hello"` (`type is str`) | Đúng như kết quả mong đợi | Pass |
| V2-031-BB-02 | `value`: P1; `self.locale`: P2 | `self.locale = None` | `s = LazyI18nString({"en": "Hello"})` | Chính đối tượng `s` (`LazyI18nString`) | Đúng như kết quả mong đợi | Pass |
| V2-031-BB-03 | `value`: P2 (`tuple`) | `self.locale = None` | `(Decimal("1.50"), dt.date(2026, 6, 1))` | `["1.50", "2026-06-01"]` | Đúng như kết quả mong đợi | Pass |
| V2-031-BB-04 | `value`: P3 (`dt.datetime`) | `_localize_datetime` trả về datetime đã localize | `dt.datetime(2026, 6, 1, 10, 30, 0, tzinfo=dt.UTC)` | Chuỗi ISO từ `_localize_datetime(value).isoformat()` | Đúng như kết quả mong đợi | Pass |
| V2-031-BB-05 | `value`: P4 (`dt.date`, `dt.time`) | — | `dt.date(2026, 6, 1)` và `dt.time(14, 5, 0)` | `"2026-06-01"` và `"14:05:00"` | Đúng như kết quả mong đợi | Pass |
| V2-031-BB-06 | `value`: P5 (`Decimal`) | — | `Decimal("12.34")` | `"12.34"` | Đúng như kết quả mong đợi | Pass |
| V2-031-BB-07 | `value`: P6 (nguyên thủy JSON) | — | `None`, `True`, `42`, `3.14`, `"abc"`, `{"k": 1}` | Trả về nguyên giá trị ban đầu | Đúng như kết quả mong đợi | Pass |
| V2-031-BB-08 | `value`: P7 (đối tượng tùy ý) | `class Obj: __str__ -> "custom"` | `Obj()` | `"custom"` | Đúng như kết quả mong đợi | Pass |
