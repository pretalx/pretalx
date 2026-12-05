# Bộ kiểm thử Hộp đen hợp nhất — V2-029 (`i18n_string`)

- **File nguồn:** `src/pretalx/cfp/flow/utils.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_029_i18n_string.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `data` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài chuỗi `data`: `""` (0 ký tự), `"a"` (1 ký tự).
  - `locales` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử `len(locales)`: `0`, `1`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `data` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: LazyI18nString; P2: Promise (gettext_lazy); P3: str; P4: dict (có sẵn bản dịch một phần hoặc đầy đủ); P5: kiểu khác (None, int) | — | độ dài chuỗi `data`: `""` (0 ký tự), `"a"` (1 ký tự) |
| `locales` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng []; P2: chỉ chứa 'en'; P3: chứa locale khác 'en' chưa có trong data; P4: chứa locale khác 'en' đã có trong data | — | số phần tử `len(locales)`: `0`, `1` |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-029-BB-01` | Phân hoạch | data: P1 | s = LazyI18nString({'en': 'Hi'}) | i18n_string(s, ['en', 'de']) | Trả về chính đối tượng s | Đúng như kết quả mong đợi | **Pass** |
| `V2-029-BB-02` | Phân hoạch | data: P2; locales: P3 | gettext_lazy('Hello') | i18n_string(gettext_lazy('Hello'), ['en', 'de']) | LazyI18nString có data['en'] == 'Hello' và data['de'] được dịch từ 'Hello' | Đúng như kết quả mong đợi | **Pass** |
| `V2-029-BB-03` | Phân hoạch | data: P3; locales: P3 | — | i18n_string('Title', ['en', 'fr']) | LazyI18nString có 'en': 'Title' và 'fr' được dịch | Đúng như kết quả mong đợi | **Pass** |
| `V2-029-BB-04` | Phân hoạch | data: P4; locales: P3 & P4 | src = {'en': 'Hi', 'de': 'Hallo'} | i18n_string(src, ['en', 'de', 'fr']) | Giữ nguyên 'de': 'Hallo', điền 'fr', không làm thay đổi src gốc | Đúng như kết quả mong đợi | **Pass** |
| `V2-029-BB-05` | Phân hoạch | data: P5 (None); locales: P2 | — | i18n_string(None, ['en']) | LazyI18nString({'en': ''}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-029-BB-06` | Biên | len(locales) = 0 (min) | — | i18n_string('Hi', []) | LazyI18nString({'en': 'Hi'}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-029-BB-07` | Cận biên | len(locales) = 1 (min+1) | — | i18n_string('Hi', ['de']) | LazyI18nString có 'en': 'Hi' và 'de' được dịch | Đúng như kết quả mong đợi | **Pass** |
| `V2-029-BB-08` | Biên | len(data) = 0 ('') | — | i18n_string('', ['de']) | LazyI18nString có 'en': '' và 'de' từ gettext('') | Đúng như kết quả mong đợi | **Pass** |
| `V2-029-BB-09` | Cận biên | len(data) = 1 ('a') | — | i18n_string('a', ['de']) | LazyI18nString có 'en': 'a' và 'de' từ gettext('a') | Đúng như kết quả mong đợi | **Pass** |
