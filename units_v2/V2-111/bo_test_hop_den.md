# Kiểm thử Hộp đen hợp nhất — V2-111 (`Event.clean`)

- **File nguồn:** `src/pretalx/event/models/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_111_Event_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Ngày bắt đầu (self.date_from) | Ngày (bước nhảy 1 ngày) | 2026-06-10 | 2026-06-11 (biên - 1 ngày), 2026-06-12 (biên: bằng date_to = 2026-06-12), 2026-06-13 (biên + 1 ngày) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Mã định danh sự kiện (self.slug), Cờ tạo mới (self._state.adding), Ngày kết thúc (self.date_to), Ngôn ngữ mặc định (self.locale), Danh sách ngôn ngữ hoạt động (self.locales).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Mã định danh sự kiện (self.slug) | P1: chữ thường duy nhất; P2: có chữ hoa (được chuyển về chữ thường); P3: rỗng hoặc None | P4: trùng với sự kiện khác |
| Cờ tạo mới (self._state.adding) | P1: True (không loại trừ bản ghi nào); P2: False (loại trừ chính sự kiện đang sửa) | — |
| Ngày bắt đầu (self.date_from) | P1: nhỏ hơn date_to; P2: bằng date_to; P3: rỗng (None) | P4: lớn hơn date_to |
| Ngày kết thúc (self.date_to) | P1: ngày hợp lệ (>= date_from); P2: rỗng (None) | P3: nhỏ hơn date_from |
| Ngôn ngữ mặc định (self.locale) | P1: nằm trong self.locales; P2: rỗng hoặc None | P3: không nằm trong self.locales (khi self.locales khác rỗng) |
| Danh sách ngôn ngữ hoạt động (self.locales) | P1: chứa self.locale; P2: rỗng | P3: khác rỗng nhưng không chứa self.locale |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-111-BB-01` | Phân hoạch | slug: P2; _state.adding: P1; date_from: P1; date_to: P1; locale: P1; locales: P1 | event mới, slug 'myconf' chưa tồn tại | slug='MyConf', date 2026-06-10→2026-06-12, locale='en', locales=['en'] | Không lỗi; event.slug == 'myconf' | Đúng như kết quả mong đợi | **Pass** |
| `V2-111-BB-02` | Phân hoạch | slug: P1; _state.adding: P2; date_from: P2; date_to: P1; locale: P1; locales: P2 | event đã lưu với slug 'myconf' | gọi clean() trên chính event đó: slug='myconf', date_from=date_to=2026-06-12, locale='de', locales=[] | Không lỗi (tự loại trừ chính nó; locales rỗng nên bỏ qua kiểm tra locale) | Đúng như kết quả mong đợi | **Pass** |
| `V2-111-BB-03` | Phân hoạch | slug: P3; _state.adding: P1; date_from: P3; date_to: P1; locale: P1; locales: P1 | event mới | slug='', date_from=None, date_to=2026-06-12, locale='en', locales=['en'] | Không lỗi (slug rỗng bỏ qua kiểm tra trùng; không so sánh ngày) | Đúng như kết quả mong đợi | **Pass** |
| `V2-111-BB-04` | Phân hoạch | slug: P4; _state.adding: P1; date_from: P1; date_to: P1; locale: P1; locales: P1 | đã có event slug 'myconf' | event mới slug='MyConf', date 06-10→06-12, locale='en', locales=['en'] | ValidationError {'slug': 'This short name is already taken, ...'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-111-BB-05` | Phân hoạch | slug: P1; _state.adding: P1; date_from: P4; date_to: P3; locale: P1; locales: P1 | - | slug='newconf', date_from=2026-06-13, date_to=2026-06-12, locale='en', locales=['en'] | ValidationError {'date_from': phrases.orga.event_date_start_invalid} | Đúng như kết quả mong đợi | **Pass** |
| `V2-111-BB-06` | Phân hoạch | slug: P1; _state.adding: P1; date_from: P1; date_to: P1; locale: P3; locales: P3 | - | slug='newconf', date 06-10→06-12, locale='de', locales=['en','fr'] | ValidationError {'locale': 'Your default language needs to be one of your active languages.'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-111-BB-07` | Biên | date_from = 2026-06-12 (bằng date_to) | - | date_from=2026-06-12, date_to=2026-06-12 | Không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-111-BB-08` | Cận biên | date_from = 2026-06-11 (date_to - 1 ngày) | - | date_from=2026-06-11, date_to=2026-06-12 | Không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-111-BB-09` | Cận biên | date_from = 2026-06-13 (date_to + 1 ngày) | - | date_from=2026-06-13, date_to=2026-06-12 | ValidationError {'date_from': phrases.orga.event_date_start_invalid} | Đúng như kết quả mong đợi | **Pass** |
| `V2-111-BB-10` | Phân hoạch | slug: P1; _state.adding: P1; date_from: P1; date_to: P2; locale: P2; locales: P1 | event mới | slug='newconf', date_from=2026-06-10, date_to=None, locale='', locales=['en'] | Không lỗi (date_to rỗng bỏ qua so sánh ngày; locale rỗng bỏ qua kiểm tra locale) | Đúng như kết quả mong đợi | **Pass** |
