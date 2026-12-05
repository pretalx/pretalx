# Bộ kiểm thử Hộp đen hợp nhất — V2-127 (`are_featured_submissions_visible`)

- **File nguồn:** `src/pretalx/agenda/rules.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_127_are_featured_submissions_visible.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `event.is_public`, `event.get_feature_flag('show_featured')`, `is_agenda_visible(user`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event.is_public` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True; P2: False → trả về False | — | không có biên số – chỉ phân hoạch |
| `event.get_feature_flag('show_featured')` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: 'never' → False; P2: 'always' → True (khi is_public=True); P3: giá trị khác (vd 'pre_schedule') → phụ thuộc is_agenda_visible và current_schedule | — | không có biên số – chỉ phân hoạch |
| `is_agenda_visible(user` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | event) & event.current_schedule | P1: is_agenda_visible=False → True; P2: is_agenda_visible=True và current_schedule=None → True; P3: is_agenda_visible=True và current_schedule truthy → False | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-127-BB-01` | Phân hoạch | is_public: P2; show_featured: P2 | event.is_public=False, show_featured='always' | are_featured_submissions_visible(user, event) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-127-BB-02` | Phân hoạch | is_public: P1; show_featured: P1 | event.is_public=True, show_featured='never' | are_featured_submissions_visible(user, event) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-127-BB-03` | Phân hoạch | is_public: P1; show_featured: P2 | event.is_public=True, show_featured='always' | are_featured_submissions_visible(user, event) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-127-BB-04` | Phân hoạch | is_public: P1; show_featured: P3; agenda/schedule: P1 | show_featured='pre_schedule', is_agenda_visible=False, current_schedule=obj | are_featured_submissions_visible(user, event) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-127-BB-05` | Phân hoạch | is_public: P1; show_featured: P3; agenda/schedule: P2 | show_featured='pre_schedule', is_agenda_visible=True, current_schedule=None | are_featured_submissions_visible(user, event) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-127-BB-06` | Phân hoạch | is_public: P1; show_featured: P3; agenda/schedule: P3 | show_featured='pre_schedule', is_agenda_visible=True, current_schedule=obj | are_featured_submissions_visible(user, event) | False | Đúng như kết quả mong đợi | **Pass** |
