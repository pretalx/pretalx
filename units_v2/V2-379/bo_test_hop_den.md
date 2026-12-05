# Kiểm thử Hộp đen hợp nhất — V2-379 (`annotate_assigned_reviews`)

- **File nguồn:** `src/pretalx/submission/domain/queries/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_379_annotate_assigned_reviews.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách.query.annotations | P1: đã chứa khóa "is_assigned"; P2: chưa chứa khóa "is_assigned" | — |
| Event | P1: đối tượng sự kiện hợp lệ | — |
| User | P1: người dùng có assigned_reviews.filter(...) hợp lệ | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-379-BB-01` | Phân hoạch | annotations: P1; event: P1; user: P1 | queryset.query.annotations = {"is_assigned": ...} | annotate_assigned_reviews(queryset, event, user) | Trả về nguyên queryset, không gọi user.assigned_reviews.filter và queryset.annotate | Đúng như kết quả mong đợi | **Pass** |
| `V2-379-BB-02` | Phân hoạch | annotations: P2; event: P1; user: P1 | queryset.query.annotations = {} | annotate_assigned_reviews(queryset, event, user) | Gọi user.assigned_reviews.filter(event=event, pk=OuterRef("pk")), gọi queryset.annotate(is_assigned=Exists(Subquery(assigned))) và trả về kết quả annotate | Đúng như kết quả mong đợi | **Pass** |
