# Bộ kiểm thử Hộp đen hợp nhất — V2-031 (`JSONSerializer.format_value`)

- **File nguồn:** `src/pretalx/common/tables/export.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_031_JSONSerializer_format_value.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `value` — Kiểu/bước: `float / Decimal (2 chữ số thập phân) (ε = 0.01)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử của `list`/`tuple`/`set`: `0`, `1`.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.locale`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `value` | float / Decimal (2 chữ số thập phân) (ε = 0.01) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: LazyI18nString; P2: tập hợp (list/tuple/set); P3: dt.datetime; P4: dt.date / dt.time; P5: Decimal; P6: kiểu JSON nguyên thủy (None, bool, int, float, str, dict); P7: đối tượng kiểu khác | — | số phần tử của `list`/`tuple`/`set`: `0`, `1` |
| `self.locale` | int / miền có thứ tự | Norm (mặc định hợp lệ) | P1: truthy (vd. 'en'); P2: falsy (None / '') | — | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-031-BB-01` | Phân hoạch | value: P1; self.locale: P1 | self.locale = 'en' | LazyI18nString({'en': 'Hello'}) | Chuỗi 'Hello' (type is str) | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-02` | Phân hoạch | value: P1; self.locale: P2 | self.locale = None | s = LazyI18nString({'en': 'Hello'}) | Chính đối tượng s (LazyI18nString) | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-03` | Phân hoạch | value: P2 (tuple) | self.locale = None | (Decimal('1.50'), dt.date(2026, 6, 1)) | ['1.50', '2026-06-01'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-04` | Phân hoạch | value: P3 (dt.datetime) | _localize_datetime trả về datetime đã localize | dt.datetime(2026, 6, 1, 10, 30, 0, tzinfo=dt.UTC) | Chuỗi ISO từ _localize_datetime(value).isoformat() | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-05` | Phân hoạch | value: P4 (dt.date, dt.time) | — | dt.date(2026, 6, 1) và dt.time(14, 5, 0) | '2026-06-01' và '14:05:00' | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-06` | Phân hoạch | value: P5 (Decimal) | — | Decimal('12.34') | '12.34' | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-07` | Phân hoạch | value: P6 (nguyên thủy JSON) | — | None, True, 42, 3.14, 'abc', {'k': 1} | Trả về nguyên giá trị ban đầu | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-08` | Phân hoạch | value: P7 (đối tượng tùy ý) | class Obj: __str__ -> 'custom' | Obj() | 'custom' | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-09` | Biên | len(list) = 0 ([]) | self.locale = None | [] | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-10` | Cận biên | len(list) = 1 ([Decimal('0.01')]) | self.locale = None | [Decimal('0.01')] | ['0.01'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-11` | Biên | len(set) = 0 (set()) | self.locale = None | set() | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-031-BB-12` | Cận biên | len(set) = 1 ({1}) | self.locale = None | {1} | [1] | Đúng như kết quả mong đợi | **Pass** |
