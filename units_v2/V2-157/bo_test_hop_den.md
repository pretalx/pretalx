# Kiểm thử Hộp đen hợp nhất — V2-157 (`TemplateColumn.__init__`)

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_157_TemplateColumn___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tham số bổ sung['context_object_name'] | P1: chuỗi không rỗng → gán self.context_object_name; P2: không truyền, None hoặc '' → giữ mặc định 'record' | Không có |
| Placeholder | P1: None → giữ mặc định '&mdash;'; P2: khác None (kể cả '' hoặc 'N/A') → gán self.placeholder | Không có |
| Template_context | P1: None hoặc {} → self.template_context == {}; P2: dict không rỗng → giữ nguyên dict | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-157-BB-01` | Phân hoạch | context_object_name: P2; placeholder: P1; template_context: P1 | Khởi tạo mặc định | TemplateColumn(template_code='x') | context_object_name == 'record', placeholder == '&mdash;', template_context == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-157-BB-02` | Phân hoạch | context_object_name: P1; placeholder: P2; template_context: P2 | Truyền đầy đủ tùy chọn | TemplateColumn(template_code='x', context_object_name='submission', placeholder='-', template_context={'a': 1}) | context_object_name == 'submission', placeholder == '-', template_context == {'a': 1} | Đúng như kết quả mong đợi | **Pass** |
| `V2-157-BB-03` | Phân hoạch | context_object_name: P2 (''); placeholder: P2 ('') | Truyền chuỗi rỗng | TemplateColumn(template_code='x', context_object_name='', placeholder='') | context_object_name == 'record', placeholder == '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-157-BB-04` | Phân hoạch | context_object_name: P2 (None); template_context: P1 ({}) | Truyền None và dict rỗng | TemplateColumn(template_code='x', context_object_name=None, template_context={}) | context_object_name == 'record', template_context == {} | Đúng như kết quả mong đợi | **Pass** |
