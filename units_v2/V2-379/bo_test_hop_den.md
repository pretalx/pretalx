# Bộ kiểm thử Hộp đen hợp nhất — V2-379 (`annotate_assigned_reviews`)

- **File nguồn:** `src/pretalx/submission/domain/queries/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_379_annotate_assigned_reviews.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `queryset.query.annotations`, `event`, `user`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `queryset.query.annotations` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đã chứa khóa "is_assigned"; P2: chưa chứa khóa "is_assigned" | - | không có biên số – chỉ phân hoạch |
| `event` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng sự kiện hợp lệ | - | không có biên số – chỉ phân hoạch |
| `user` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: người dùng có assigned_reviews.filter(...) hợp lệ | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-379-BB-01` | Phân hoạch | annotations: P1; event: P1; user: P1 | queryset.query.annotations = {"is_assigned": ...} | annotate_assigned_reviews(queryset, event, user) | Trả về nguyên queryset, không gọi user.assigned_reviews.filter và queryset.annotate | Đúng như kết quả mong đợi | **Pass** |
| `V2-379-BB-02` | Phân hoạch | annotations: P2; event: P1; user: P1 | queryset.query.annotations = {} | annotate_assigned_reviews(queryset, event, user) | Gọi user.assigned_reviews.filter(event=event, pk=OuterRef("pk")), gọi queryset.annotate(is_assigned=Exists(Subquery(assigned))) và trả về kết quả annotate | Đúng như kết quả mong đợi | **Pass** |
