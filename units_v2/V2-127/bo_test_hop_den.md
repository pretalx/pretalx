# Kiểm thử Hộp đen hợp nhất — V2-127 (`are_featured_submissions_visible`)

- **File nguồn:** `src/pretalx/agenda/rules.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_127_are_featured_submissions_visible.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event.is_public | P1: True; P2: False → trả về False | — |
| Event.get_feature_flag('show_featured') | P1: 'never' → False; P2: 'always' → True (khi is_public=True); P3: giá trị khác (vd 'pre_schedule') → phụ thuộc is_agenda_visible và current_schedule | — |
| Is_agenda_visible(user | event) & event.current_schedule | P1: is_agenda_visible=False → True; P2: is_agenda_visible=True và current_schedule=None → True; P3: is_agenda_visible=True và current_schedule truthy → False |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-127-BB-01` | Phân hoạch | is_public: P2; show_featured: P2 | event.is_public=False, show_featured='always' | are_featured_submissions_visible(user, event) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-127-BB-02` | Phân hoạch | is_public: P1; show_featured: P1 | event.is_public=True, show_featured='never' | are_featured_submissions_visible(user, event) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-127-BB-03` | Phân hoạch | is_public: P1; show_featured: P2 | event.is_public=True, show_featured='always' | are_featured_submissions_visible(user, event) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-127-BB-04` | Phân hoạch | is_public: P1; show_featured: P3; agenda/schedule: P1 | show_featured='pre_schedule', is_agenda_visible=False, current_schedule=obj | are_featured_submissions_visible(user, event) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-127-BB-05` | Phân hoạch | is_public: P1; show_featured: P3; agenda/schedule: P2 | show_featured='pre_schedule', is_agenda_visible=True, current_schedule=None | are_featured_submissions_visible(user, event) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-127-BB-06` | Phân hoạch | is_public: P1; show_featured: P3; agenda/schedule: P3 | show_featured='pre_schedule', is_agenda_visible=True, current_schedule=obj | are_featured_submissions_visible(user, event) | False | Đúng như kết quả mong đợi | **Pass** |
