# U120 · `Event.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/models/event.py` (dòng 465–481)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U120_Event_clean.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `date_from vs date_to`, `slug`, `_state.adding`, `locale vs locales`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`date_from vs date_to`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| slug | P1: chữ thường; P2: có chữ hoa (bị lowercase); P3: rỗng/None | P4: trùng slug event khác → ValidationError | không có biên số – chỉ phân hoạch |
| _state.adding | P1: True (exclude_event=None); P2: False (exclude self) | - | không có biên số – chỉ phân hoạch |
| date_from vs date_to | P1: date_from < date_to; P2: date_from == date_to; P3: một trong hai None | P4: date_from > date_to | date_from = date_to-1 ngày, date_to, date_to+1 ngày |
| locale vs locales | P1: locale ∈ locales; P2: locale hoặc locales rỗng | P3: locale ∉ locales | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U120-BB-01 | slug: P2; _state.adding: P1; date_from vs date_to: P1; locale vs locales: P1 | event mới, slug 'myconf' chưa tồn tại | slug='MyConf', date 2026-06-10→2026-06-12, locale='en', locales=['en'] | Không lỗi; event.slug == 'myconf' | Đúng như kết quả mong đợi | Pass |
| U120-BB-02 | slug: P1; _state.adding: P2; date_from vs date_to: P2; locale vs locales: P2 | event đã lưu với slug 'myconf' | gọi clean() trên chính event đó: slug='myconf', date_from=date_to=2026-06-12, locale='de', locales=[] | Không lỗi (tự loại trừ chính nó; locales rỗng nên bỏ qua kiểm tra locale) | Đúng như kết quả mong đợi | Pass |
| U120-BB-03 | slug: P3; _state.adding: P1; date_from vs date_to: P3; locale vs locales: P1 | event mới | slug='', date_from=None, date_to=2026-06-12, locale='en', locales=['en'] | Không lỗi (slug rỗng bỏ qua kiểm tra trùng; không so sánh ngày) | Đúng như kết quả mong đợi | Pass |
| U120-BB-04 | slug: P4; _state.adding: P1; date_from vs date_to: P1; locale vs locales: P1 | đã có event slug 'myconf' | event mới slug='MyConf', date 06-10→06-12, locale='en', locales=['en'] | ValidationError {'slug': 'This short name is already taken, ...'} | Đúng như kết quả mong đợi | Pass |
| U120-BB-05 | slug: P1; _state.adding: P1; date_from vs date_to: P4; locale vs locales: P1 | - | slug='newconf', date_from=2026-06-13, date_to=2026-06-12, locale='en', locales=['en'] | ValidationError {'date_from': phrases.orga.event_date_start_invalid} | Đúng như kết quả mong đợi | Pass |
| U120-BB-06 | slug: P1; _state.adding: P1; date_from vs date_to: P1; locale vs locales: P3 | - | slug='newconf', date 06-10→06-12, locale='de', locales=['en','fr'] | ValidationError {'locale': 'Your default language needs to be one of your active languages.'} | Đúng như kết quả mong đợi | Pass |
