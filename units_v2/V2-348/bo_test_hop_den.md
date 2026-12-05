# Kiểm thử Hộp đen hợp nhất — V2-348 (`ReviewAssignment.form_invalid`)

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_348_ReviewAssignment_form_invalid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Is_htmx(self.request) | P1: True (request HTMX) → render partial template; P2: False (request thường) → gọi super().form_invalid(form) | Không có |
| Self.request.POST.get("_field", "") | P1: mã trường tồn tại trong form → truyền form[field_code] vào context | P2: mã trường không tồn tại trong form (hoặc thiếu _field → "" không có trong form) → KeyError |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-348-BB-01` | Phân hoạch | is_htmx: P1 (True); _field: P1 | form = {"reviewer_1": bound_field}, self.form_type = "reviewer" | HTMX request với POST={"_field": "reviewer_1"} | Gọi render(request, "orga/review/assignment.html#assignment-field", {"form_field": bound_field, "field_code": "reviewer_1", "direction": "reviewer"}) và trả về response | Đúng như kết quả mong đợi | **Pass** |
| `V2-348-BB-02` | Phân hoạch | is_htmx: P1 (True); _field: P2 (không tồn tại) | form = {"reviewer_1": bound_field} | HTMX request với POST={"_field": "missing"} | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
| `V2-348-BB-03` | Phân hoạch | is_htmx: P2 (False) | super().form_invalid trả về super_resp | Request thường (không có header HTMX), form bất kỳ | Gọi super().form_invalid(form) và trả về super_resp; không gọi render | Đúng như kết quả mong đợi | **Pass** |
