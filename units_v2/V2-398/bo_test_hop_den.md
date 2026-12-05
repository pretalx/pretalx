# Kiểm thử Hộp đen hợp nhất — V2-398 (`can_view_reviews`)

- **File nguồn:** `src/pretalx/submission/rules.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_398_can_view_reviews.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Can_view_all_reviews(user, obj) | P1: True (được xem tất cả review); P2: False | — |
| Obj.event.active_review_phase | P1: None; P2: can_see_other_reviews == "after_review"; P3: can_see_other_reviews != "after_review" (vd. "never") | — |
| Submission.reviews.filter(user=user).exists() | P1: True (người dùng đã viết review); P2: False (chưa viết review) | — |
| Obj | P1: đối tượng submission trực tiếp; P2: đối tượng bọc có .submission | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-398-BB-01` | Phân hoạch | can_view_all_reviews: P1 | can_view_all_reviews stub trả về True | can_view_reviews(user, obj) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-398-BB-02` | Phân hoạch | can_view_all_reviews: P2; phase: P1 | can_view_all_reviews trả về False | obj.event.active_review_phase=None | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-398-BB-03` | Phân hoạch | can_view_all_reviews: P2; phase: P3; exists: P1 | can_view_all_reviews trả về False | phase.can_see_other_reviews="never", exists=True | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-398-BB-04` | Phân hoạch | can_view_all_reviews: P2; phase: P2; exists: P2 | can_view_all_reviews trả về False | phase.can_see_other_reviews="after_review", exists=False | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-398-BB-05` | Phân hoạch | can_view_all_reviews: P2; phase: P2; exists: P1; obj: P1 | can_view_all_reviews trả về False | phase.can_see_other_reviews="after_review", exists=True, obj là submission | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-398-BB-06` | Phân hoạch | can_view_all_reviews: P2; phase: P2; exists: P1; obj: P2 | can_view_all_reviews trả về False | wrapper có .event và .submission với exists=True | True | Đúng như kết quả mong đợi | **Pass** |
