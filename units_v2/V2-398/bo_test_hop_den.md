# Bộ kiểm thử Hộp đen hợp nhất — V2-398 (`can_view_reviews`)

- **File nguồn:** `src/pretalx/submission/rules.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_398_can_view_reviews.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `can_view_all_reviews(user, obj)`, `obj.event.active_review_phase`, `submission.reviews.filter(user=user).exists()`, `obj`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `can_view_all_reviews(user, obj)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (được xem tất cả review); P2: False | - | không có biên số – chỉ phân hoạch (bool) |
| `obj.event.active_review_phase` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None; P2: can_see_other_reviews == "after_review"; P3: can_see_other_reviews != "after_review" (vd. "never") | - | không có biên số – chỉ phân hoạch |
| `submission.reviews.filter(user=user).exists()` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (người dùng đã viết review); P2: False (chưa viết review) | - | không có biên số – chỉ phân hoạch (bool) |
| `obj` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng submission trực tiếp; P2: đối tượng bọc có .submission | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-398-BB-01` | Phân hoạch | can_view_all_reviews: P1 | can_view_all_reviews stub trả về True | can_view_reviews(user, obj) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-398-BB-02` | Phân hoạch | can_view_all_reviews: P2; phase: P1 | can_view_all_reviews trả về False | obj.event.active_review_phase=None | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-398-BB-03` | Phân hoạch | can_view_all_reviews: P2; phase: P3; exists: P1 | can_view_all_reviews trả về False | phase.can_see_other_reviews="never", exists=True | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-398-BB-04` | Phân hoạch | can_view_all_reviews: P2; phase: P2; exists: P2 | can_view_all_reviews trả về False | phase.can_see_other_reviews="after_review", exists=False | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-398-BB-05` | Phân hoạch | can_view_all_reviews: P2; phase: P2; exists: P1; obj: P1 | can_view_all_reviews trả về False | phase.can_see_other_reviews="after_review", exists=True, obj là submission | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-398-BB-06` | Phân hoạch | can_view_all_reviews: P2; phase: P2; exists: P1; obj: P2 | can_view_all_reviews trả về False | wrapper có .event và .submission với exists=True | True | Đúng như kết quả mong đợi | **Pass** |
