# Kiểm thử Hộp đen hợp nhất — V2-103 (`InfoStep.get_context_data`)

- **File nguồn:** `src/pretalx/cfp/flow/steps.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_103_InfoStep_get_context_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Tập biểu mẫu tài nguyên (`self.resource_formset`) | Số lượng phần tử (bước nhảy 1) | 3 biểu mẫu | số biểu mẫu (`len(formset.forms)`): `0` (biên rỗng, không thể < 0), `1` (cận biên `0+1`), `2` (cận biên `0+2`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Tệp tài nguyên đã lưu (`self._get_stored_resource_files()`), Bật tính năng tài nguyên (`self._resources_enabled`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tập biểu mẫu tài nguyên (`self.resource_formset`) | P1: None (falsy); P2: formset truthy có danh sách forms rỗng; P3: formset truthy có forms không rỗng | — |
| Tệp tài nguyên đã lưu (`self._get_stored_resource_files()`) | P1: có khóa `f"{form.prefix}-resource"` khớp; P2: không có khóa khớp | — |
| Bật tính năng tài nguyên (`self._resources_enabled`) | P1: False; P2: True | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-103-BB-01` | Phân hoạch | resource_formset: P1 (None); _resources_enabled: P1 (False) | super().get_context_data trả về {'base': 1} | get_context_data(extra='x') | {'base': 1, 'extra': 'x', 'resource_formset': None, 'resources_enabled': False}; không có 'force_multipart' | Đúng như kết quả mong đợi | **Pass** |
| `V2-103-BB-02` | Phân hoạch | resource_formset: P1 (None); _resources_enabled: P2 (True) | super().get_context_data trả về {} | get_context_data() | result['resources_enabled'] is True, result['force_multipart'] is True, result['resource_formset'] is None | Đúng như kết quả mong đợi | **Pass** |
| `V2-103-BB-03` | Phân hoạch | resource_formset: P3; stored_files: P1 (khớp khóa); _resources_enabled: P2 (True) | form.prefix='resource-0', stored_files={'resource-0-resource': file(name='slides.pdf')} | get_context_data() | widget.stored_filename == 'slides.pdf', result['force_multipart'] is True, result['resource_formset'] is formset | Đúng như kết quả mong đợi | **Pass** |
| `V2-103-BB-04` | Phân hoạch | resource_formset: P3; stored_files: P2 (không khớp khóa); _resources_enabled: P1 (False) | form.prefix='resource-0', stored_files={} | get_context_data() | widget.stored_filename is None, không có 'force_multipart' | Đúng như kết quả mong đợi | **Pass** |
| `V2-103-BB-05` | Phân hoạch | resource_formset: P2 (forms=[]); _resources_enabled: P2 (True) | formset truthy với forms=[] | get_context_data() | Không lỗi; result['resource_formset'] is formset, result['force_multipart'] is True | Đúng như kết quả mong đợi | **Pass** |
| `V2-103-BVA-01` | Biên | len(formset.forms) = 0 | formset truthy với forms=[], _resources_enabled=False | get_context_data() | Vòng lặp 0 lần; result['resource_formset'] is formset | Đúng như kết quả mong đợi | **Pass** |
| `V2-103-BVA-02` | Cận biên | len(formset.forms) = 1 | formset có 1 form (prefix='r-0'), stored_files={'r-0-resource': file('a.pdf')} | get_context_data() | Vòng lặp 1 lần; forms[0].fields['resource'].widget.stored_filename == 'a.pdf' | Đúng như kết quả mong đợi | **Pass** |
| `V2-103-BVA-03` | Cận biên | len(formset.forms) = 2 | formset có 2 form (r-0, r-1), chỉ r-0 có file 'a.pdf' | get_context_data() | Vòng lặp 2 lần; forms[0] có 'a.pdf', forms[1] có None | Đúng như kết quả mong đợi | **Pass** |
