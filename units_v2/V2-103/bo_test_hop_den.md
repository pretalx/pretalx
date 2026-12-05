# Bộ kiểm thử Hộp đen hợp nhất — V2-103 (`InfoStep.get_context_data`)

- **File nguồn:** `src/pretalx/cfp/flow/steps.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_103_InfoStep_get_context_data.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.resource_formset` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `len(formset.forms)`: 0 (biên), 1, 2 (cận biên).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self._get_stored_resource_files()`, `self._resources_enabled`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.resource_formset` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None (falsy); P2: formset truthy có forms rỗng; P3: formset truthy có forms không rỗng | — | `len(formset.forms)`: 0 (biên), 1, 2 (cận biên) |
| `self._get_stored_resource_files()` | int / miền có thứ tự | Norm (mặc định hợp lệ) | P1: có khóa f"{form.prefix}-resource" khớp; P2: không có khóa khớp | — | Không có biên số – chỉ phân hoạch |
| `self._resources_enabled` | bool | Norm (mặc định hợp lệ) | P1: False; P2: True | — | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-103-BB-01` | Phân hoạch | resource_formset: P1 (None); _resources_enabled: P1 (False) | super().get_context_data trả về {'base': 1} | get_context_data(extra='x') | {'base': 1, 'extra': 'x', 'resource_formset': None, 'resources_enabled': False}; không có 'force_multipart' | Đúng như kết quả mong đợi | **Pass** |
| `V2-103-BB-02` | Phân hoạch | resource_formset: P1 (None); _resources_enabled: P2 (True) | super().get_context_data trả về {} | get_context_data() | result['resources_enabled'] is True, result['force_multipart'] is True, result['resource_formset'] is None | Đúng như kết quả mong đợi | **Pass** |
| `V2-103-BB-03` | Phân hoạch | resource_formset: P3; stored_files: P1 (khớp khóa); _resources_enabled: P2 (True) | form.prefix='resource-0', stored_files={'resource-0-resource': file(name='slides.pdf')} | get_context_data() | widget.stored_filename == 'slides.pdf', result['force_multipart'] is True, result['resource_formset'] is formset | Đúng như kết quả mong đợi | **Pass** |
| `V2-103-BB-04` | Phân hoạch | resource_formset: P3; stored_files: P2 (không khớp khóa); _resources_enabled: P1 (False) | form.prefix='resource-0', stored_files={} | get_context_data() | widget.stored_filename is None, không có 'force_multipart' | Đúng như kết quả mong đợi | **Pass** |
| `V2-103-BB-05` | Phân hoạch | resource_formset: P2 (forms=[]); _resources_enabled: P2 (True) | formset truthy với forms=[] | get_context_data() | Không lỗi; result['resource_formset'] is formset, result['force_multipart'] is True | Đúng như kết quả mong đợi | **Pass** |
| `V2-103-BVA-01` | Biên | len(formset.forms) = 0 | formset truthy với forms=[], _resources_enabled=False | get_context_data() | Vòng lặp 0 lần; result['resource_formset'] is formset | Đúng như kết quả mong đợi | **Pass** |
| `V2-103-BVA-02` | Cận biên | len(formset.forms) = 1 | formset có 1 form (prefix='r-0'), stored_files={'r-0-resource': file('a.pdf')} | get_context_data() | Vòng lặp 1 lần; forms[0].fields['resource'].widget.stored_filename == 'a.pdf' | Đúng như kết quả mong đợi | **Pass** |
| `V2-103-BVA-03` | Cận biên | len(formset.forms) = 2 | formset có 2 form (r-0, r-1), chỉ r-0 có file 'a.pdf' | get_context_data() | Vòng lặp 2 lần; forms[0] có 'a.pdf', forms[1] có None | Đúng như kết quả mong đợi | **Pass** |
