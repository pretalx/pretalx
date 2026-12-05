# Kiểm thử Hộp đen hợp nhất — V2-273 (`CRUDView.form_handler`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_273_CRUDView_form_handler.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.object | P1: đối tượng hiện có (chế độ cập nhật); P2: None (chế độ tạo mới) | không có |
| Request (POST, FILES) | P1: request mang dữ liệu POST/FILES hợp lệ khiến form.is_valid() trả về True | P2: request mang dữ liệu khiến form.is_valid() trả về False |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-273-BB-01` | Phân hoạch | self.object: P2 (None); request: P1 (form hợp lệ) | Stub transaction.Atomic, self.get_form trả về form có is_valid() == True | CRUDView.form_handler(self_gia, request) | Gọi self.get_form(instance=None, data=request.POST, files=request.FILES) và trả về self.form_valid(form) | Đúng như kết quả mong đợi | **Pass** |
| `V2-273-BB-02` | Phân hoạch | self.object: P1 (object); request: P2 (form không hợp lệ) | Stub transaction.Atomic, self.get_form trả về form có is_valid() == False | CRUDView.form_handler(self_gia, request) | Gọi self.get_form(instance=obj, data=request.POST, files=request.FILES) và trả về self.form_invalid(form) | Đúng như kết quả mong đợi | **Pass** |
