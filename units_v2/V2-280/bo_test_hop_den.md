# Bộ kiểm thử Hộp đen hợp nhất — V2-280 (`OrgaCRUDView.form_valid`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_280_OrgaCRUDView_form_valid.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.event`, `form / **kwargs`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.event` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có đối tượng sự kiện (truthy) → gán form.instance.event = self.request.event rồi gọi super().form_valid; P2: None (falsy) → bỏ qua gán event, gọi super().form_valid | không có | không có biên số – chỉ phân hoạch |
| `form / **kwargs` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: form hợp lệ có instance và có/không có kwargs → truyền nguyên vẹn tới super().form_valid | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-280-BB-01` | Phân hoạch | self.event: P1; form/kwargs: P1 | view.request.event = event_obj, form.instance.event = None, stub transaction.Atomic và super().form_valid | view.form_valid(form, extra=1) | form.instance.event is event_obj; trả về kết quả super().form_valid(form, extra=1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-280-BB-02` | Phân hoạch | self.event: P2; form/kwargs: P1 | view.request không có event (self.event = None), form.instance.event = 'unchanged', stub transaction.Atomic và super().form_valid | view.form_valid(form) | form.instance.event == 'unchanged' (không bị ghi đè); trả về kết quả super().form_valid(form) | Đúng như kết quả mong đợi | **Pass** |
