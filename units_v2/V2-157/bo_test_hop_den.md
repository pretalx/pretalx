# Bộ kiểm thử Hộp đen hợp nhất — V2-157 (`TemplateColumn.__init__`)

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_157_TemplateColumn___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `kwargs['context_object_name']`, `placeholder`, `template_context`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `kwargs['context_object_name']` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: chuỗi không rỗng → gán self.context_object_name; P2: không truyền, None hoặc '' → giữ mặc định 'record' | Không có | không có biên số – chỉ phân hoạch |
| `placeholder` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None → giữ mặc định '&mdash;'; P2: khác None (kể cả '' hoặc 'N/A') → gán self.placeholder | Không có | không có biên số – chỉ phân hoạch |
| `template_context` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None hoặc {} → self.template_context == {}; P2: dict không rỗng → giữ nguyên dict | Không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-157-BB-01` | Phân hoạch | context_object_name: P2; placeholder: P1; template_context: P1 | Khởi tạo mặc định | TemplateColumn(template_code='x') | context_object_name == 'record', placeholder == '&mdash;', template_context == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-157-BB-02` | Phân hoạch | context_object_name: P1; placeholder: P2; template_context: P2 | Truyền đầy đủ tùy chọn | TemplateColumn(template_code='x', context_object_name='submission', placeholder='-', template_context={'a': 1}) | context_object_name == 'submission', placeholder == '-', template_context == {'a': 1} | Đúng như kết quả mong đợi | **Pass** |
| `V2-157-BB-03` | Phân hoạch | context_object_name: P2 (''); placeholder: P2 ('') | Truyền chuỗi rỗng | TemplateColumn(template_code='x', context_object_name='', placeholder='') | context_object_name == 'record', placeholder == '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-157-BB-04` | Phân hoạch | context_object_name: P2 (None); template_context: P1 ({}) | Truyền None và dict rỗng | TemplateColumn(template_code='x', context_object_name=None, template_context={}) | context_object_name == 'record', template_context == {} | Đúng như kết quả mong đợi | **Pass** |
