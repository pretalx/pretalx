# Kiểm thử Hộp đen hợp nhất — V2-199 (`reviewer_can_create_tags`)

- **File nguồn:** `src/pretalx/submission/rules.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_199_reviewer_can_create_tags.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event.active_review_phase | P1: None; P2: có | — |
| Phase.can_tag_submissions | P1: 'create_tags'; P2: 'use_tags' / 'never' | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-199-BB-01` | Phân hoạch | active_review_phase: P1 | event không phase active | reviewer_can_create_tags(user, submission) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-199-BB-02` | Phân hoạch | active_review_phase: P2; can_tag_submissions: P1 | phase can_tag_submissions='create_tags' | (user, submission) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-199-BB-03` | Phân hoạch | active_review_phase: P2; can_tag_submissions: P2 | can_tag_submissions='use_tags' | (user, submission) | False | Đúng như kết quả mong đợi | **Pass** |
