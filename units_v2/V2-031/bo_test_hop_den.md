# Kiểm thử Hộp đen hợp nhất — V2-031 (`JSONSerializer.format_value`)

- **File nguồn:** `src/pretalx/common/tables/export.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_031_JSONSerializer_format_value.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Value | float / Decimal (2 chữ số thập phân) (ε = 0.01) | mức bình thường giữa vùng hợp lệ | số phần tử của `list`/`tuple`/`set`: `0`, `1` |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Self.locale.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Value | P1: LazyI18nString; P2: tập hợp (list/tuple/set); P3: dt.datetime; P4: dt.date / dt.time; P5: Decimal; P6: kiểu JSON nguyên thủy (None, bool, int, float, str, dict); P7: đối tượng kiểu khác | — |
| Self.locale | P1: truthy (vd. 'en'); P2: falsy (None / '') | — |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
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
