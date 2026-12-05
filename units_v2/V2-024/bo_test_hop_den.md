# Kiểm thử Hộp đen hợp nhất — V2-024 (`CfPEditorField.post`)

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_024_CfPEditorField_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.POST (hợp lệ của CfPFieldConfigForm) | P1: form hợp lệ (is_valid() == True) | P2: form không hợp lệ (is_valid() == False) → render lại modal lỗi |
| Self.field_key so với request.event.cfp.fields | P1: đã tồn tại trong cfp.fields; P2: chưa tồn tại trong cfp.fields (lấy mặc định từ default_fields()) | — |
| Tập trường tùy chọn trong form.fields | P1: không có trường giới hạn nào; P2: có các trường độ dài (min_length, max_length); P3: có max; P4: có các trường số (min_number, max_number) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-024-BB-01` | Phân hoạch | request.POST: P2 | cfp.fields = {} | Form không hợp lệ (is_valid=False) | Render orga/cfp/editor.html#field-modal, không gọi cfp.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-024-BB-02` | Phân hoạch | request.POST: P1; field_key: P1; form.fields: P1 | cfp.fields = {'title': {'visibility': 'optional'}} | Form hợp lệ chỉ có visibility='required', không có trường giới hạn | Cập nhật visibility, gọi cfp.save() & flow.update_field_config(...), render #step-content-inner với HX-Trigger='closeModal' | Đúng như kết quả mong đợi | **Pass** |
| `V2-024-BB-03` | Phân hoạch | request.POST: P1; field_key: P2; form.fields: P2 | cfp.fields = {}, default_fields() có 'abstract' | Form hợp lệ có min_length=10, max_length=500 | Khởi tạo từ default_fields(), lưu min_length=10, max_length=500, trả response HX-Trigger='closeModal' | Đúng như kết quả mong đợi | **Pass** |
| `V2-024-BB-04` | Phân hoạch | request.POST: P1; field_key: P1; form.fields: P3 | cfp.fields = {'tags': {}} | Form hợp lệ có max=5 | Lưu cfp.fields['tags']['max'] = 5, gọi cfp.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-024-BB-05` | Phân hoạch | request.POST: P1; field_key: P1; form.fields: P4 | cfp.fields = {'duration': {}} | Form hợp lệ có min_number=15, max_number=60 | Lưu cfp.fields['duration']['min'] = 15, cfp.fields['duration']['max'] = 60, gọi cfp.save() | Đúng như kết quả mong đợi | **Pass** |
