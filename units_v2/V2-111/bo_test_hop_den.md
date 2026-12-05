# Kiểm thử Hộp đen hợp nhất — V2-111 (`Event.clean`)

- **File nguồn:** `src/pretalx/event/models/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_111_Event_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Date_from vs date_to | date (YYYY-MM-DD) (ε = 1 ngày) | mức bình thường giữa vùng hợp lệ | date_from = date_to-1 ngày, date_to, date_to+1 ngày |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Slug, _state.adding, Locale vs locales.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Slug | P1: chữ thường; P2: có chữ hoa (bị lowercase); P3: rỗng/None | P4: trùng slug event khác → ValidationError |
| _state.adding | P1: True (exclude_event=None); P2: False (exclude self) | — |
| Date_from vs date_to | P1: date_from < date_to; P2: date_from == date_to; P3: một trong hai None | P4: date_from > date_to |
| Locale vs locales | P1: locale ∈ locales; P2: locale hoặc locales rỗng | P3: locale ∉ locales |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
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
