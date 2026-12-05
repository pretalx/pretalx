# Bộ kiểm thử Hộp đen hợp nhất — V2-111 (`Event.clean`)

- **File nguồn:** `src/pretalx/event/models/event.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_111_Event_clean.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `date_from vs date_to` — Kiểu/bước: `date (YYYY-MM-DD) (ε = 1 ngày)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: date_from = date_to-1 ngày, date_to, date_to+1 ngày.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `slug`, `_state.adding`, `locale vs locales`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `slug` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: chữ thường; P2: có chữ hoa (bị lowercase); P3: rỗng/None | P4: trùng slug event khác → ValidationError | Không có biên số – chỉ phân hoạch |
| `_state.adding` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True (exclude_event=None); P2: False (exclude self) | - | Không có biên số – chỉ phân hoạch |
| `date_from vs date_to` | date (YYYY-MM-DD) (ε = 1 ngày) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: date_from < date_to; P2: date_from == date_to; P3: một trong hai None | P4: date_from > date_to | date_from = date_to-1 ngày, date_to, date_to+1 ngày |
| `locale vs locales` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: locale ∈ locales; P2: locale hoặc locales rỗng | P3: locale ∉ locales | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U120-BB-01` | Phân hoạch | slug: P2; _state.adding: P1; date_from vs date_to: P1; locale vs locales: P1 | event mới, slug 'myconf' chưa tồn tại | slug='MyConf', date 2026-06-10→2026-06-12, locale='en', locales=['en'] | Không lỗi; event.slug == 'myconf' | Đúng như kết quả mong đợi | **Pass** |
| `U120-BB-02` | Phân hoạch | slug: P1; _state.adding: P2; date_from vs date_to: P2; locale vs locales: P2 | event đã lưu với slug 'myconf' | gọi clean() trên chính event đó: slug='myconf', date_from=date_to=2026-06-12, locale='de', locales=[] | Không lỗi (tự loại trừ chính nó; locales rỗng nên bỏ qua kiểm tra locale) | Đúng như kết quả mong đợi | **Pass** |
| `U120-BB-03` | Phân hoạch | slug: P3; _state.adding: P1; date_from vs date_to: P3; locale vs locales: P1 | event mới | slug='', date_from=None, date_to=2026-06-12, locale='en', locales=['en'] | Không lỗi (slug rỗng bỏ qua kiểm tra trùng; không so sánh ngày) | Đúng như kết quả mong đợi | **Pass** |
| `U120-BB-04` | Phân hoạch | slug: P4; _state.adding: P1; date_from vs date_to: P1; locale vs locales: P1 | đã có event slug 'myconf' | event mới slug='MyConf', date 06-10→06-12, locale='en', locales=['en'] | ValidationError {'slug': 'This short name is already taken, ...'} | Đúng như kết quả mong đợi | **Pass** |
| `U120-BB-05` | Phân hoạch | slug: P1; _state.adding: P1; date_from vs date_to: P4; locale vs locales: P1 | - | slug='newconf', date_from=2026-06-13, date_to=2026-06-12, locale='en', locales=['en'] | ValidationError {'date_from': phrases.orga.event_date_start_invalid} | Đúng như kết quả mong đợi | **Pass** |
| `U120-BB-06` | Phân hoạch | slug: P1; _state.adding: P1; date_from vs date_to: P1; locale vs locales: P3 | - | slug='newconf', date 06-10→06-12, locale='de', locales=['en','fr'] | ValidationError {'locale': 'Your default language needs to be one of your active languages.'} | Đúng như kết quả mong đợi | **Pass** |
| `U120-BB-07` | Biên | date: date_from == date_to | - | date_from=date_to=2026-06-12 | Không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `U120-BB-08` | Cận biên | date: date_from = date_to - 1 ngày | - | date_from=2026-06-11, date_to=2026-06-12 | Không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `U120-BB-09` | Cận biên | date: date_from = date_to + 1 ngày | - | date_from=2026-06-13, date_to=2026-06-12 | ValidationError {'date_from': phrases.orga.event_date_start_invalid} | Đúng như kết quả mong đợi | **Pass** |
