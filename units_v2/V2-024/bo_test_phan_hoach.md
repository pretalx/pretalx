# V2-024 · `CfPEditorField.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 1301–1345)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_024_CfPEditorField_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``request.POST` (hợp lệ của `CfPFieldConfigForm`)`, ``self.field_key` so với `request.event.cfp.fields``, `Tập trường tùy chọn trong `form.fields``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request.POST` (hợp lệ của `CfPFieldConfigForm`) | P1: form hợp lệ (`is_valid() == True`) | P2: form không hợp lệ (`is_valid() == False`) → render lại modal lỗi | không có biên số |
| `self.field_key` so với `request.event.cfp.fields` | P1: đã tồn tại trong `cfp.fields`; P2: chưa tồn tại trong `cfp.fields` (lấy mặc định từ `default_fields()`) | — | không có biên số |
| Tập trường tùy chọn trong `form.fields` | P1: không có trường giới hạn nào; P2: có các trường độ dài (`min_length`, `max_length`); P3: có `max`; P4: có các trường số (`min_number`, `max_number`) | — | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-024-BB-01 | `request.POST`: P2 | `cfp.fields = {}` | Form không hợp lệ (`is_valid=False`) | Render `orga/cfp/editor.html#field-modal`, không gọi `cfp.save()` | Đúng như kết quả mong đợi | Pass |
| V2-024-BB-02 | `request.POST`: P1; `field_key`: P1; `form.fields`: P1 | `cfp.fields = {"title": {"visibility": "optional"}}` | Form hợp lệ chỉ có `visibility="required"`, không có trường giới hạn | Cập nhật `visibility`, gọi `cfp.save()` & `flow.update_field_config(...)`, render `#step-content-inner` với `HX-Trigger="closeModal"` | Đúng như kết quả mong đợi | Pass |
| V2-024-BB-03 | `request.POST`: P1; `field_key`: P2; `form.fields`: P2 | `cfp.fields = {}`, `default_fields()` có `"abstract"` | Form hợp lệ có `min_length=10`, `max_length=500` | Khởi tạo từ `default_fields()`, lưu `min_length=10`, `max_length=500`, trả response `HX-Trigger="closeModal"` | Đúng như kết quả mong đợi | Pass |
| V2-024-BB-04 | `request.POST`: P1; `field_key`: P1; `form.fields`: P3 | `cfp.fields = {"tags": {}}` | Form hợp lệ có `max=5` | Lưu `cfp.fields["tags"]["max"] = 5`, gọi `cfp.save()` | Đúng như kết quả mong đợi | Pass |
| V2-024-BB-05 | `request.POST`: P1; `field_key`: P1; `form.fields`: P4 | `cfp.fields = {"duration": {}}` | Form hợp lệ có `min_number=15`, `max_number=60` | Lưu `cfp.fields["duration"]["min"] = 15`, `cfp.fields["duration"]["max"] = 60`, gọi `cfp.save()` | Đúng như kết quả mong đợi | Pass |
