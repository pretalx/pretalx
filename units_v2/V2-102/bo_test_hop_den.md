# Kiểm thử Hộp đen hợp nhất — V2-102 (`FormFlowStep.get_form`)

- **File nguồn:** `src/pretalx/cfp/flow/base.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_102_FormFlowStep_get_form.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách tệp đã lưu (`self.get_files()`) | Số lượng phần tử (bước nhảy 1) | 3 tệp | `0` (biên rỗng, không thể < 0), `1` (cận biên `0+1`), `2` (cận biên `0+2`) trong nhánh POST |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Nạp từ bộ nhớ tạm (`from_storage`), Phương thức yêu cầu (`self.request.method`), Dữ liệu biểu mẫu đã lưu (`self.get_form_data()`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Nạp từ bộ nhớ tạm (`from_storage`) | P1: False; P2: True | — |
| Phương thức yêu cầu (`self.request.method`) | P1: "GET"; P2: "POST" (khác "GET") | — |
| Dữ liệu biểu mẫu đã lưu (`self.get_form_data()`) | P1: None / {} (rỗng); P2: dict có dữ liệu | — |
| Danh sách tệp đã lưu (`self.get_files()`) | P1: None / {} (rỗng); P2: có phần tử chưa tồn tại trong FILES và chưa bị xóa; P3: có phần tử trùng khóa trong FILES; P4: có phần tử đã bị xóa (`_is_cleared(key)=True`) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-102-BB-01` | Phân hoạch | method: P1 (GET); from_storage: P1 (False); get_form_data: P1 ({}) | initial={'title': 'Init'}, stored_files={'f1': file1} | get_form(from_storage=False) | form_class nhận data=None, initial={'title': 'Init'}, files=None; gọi _annotate_stored_filenames(form, stored_files); trả về form | Đúng như kết quả mong đợi | **Pass** |
| `V2-102-BB-02` | Phân hoạch | method: P1 (GET); from_storage: P1 (False); get_form_data: P2 ({'title': 'Saved'}) | stored_files={'f1': file1} | get_form(from_storage=False) | form_class nhận data={'title': 'Saved'}, initial={}, files={'f1': file1}; gọi _annotate_stored_filenames | Đúng như kết quả mong đợi | **Pass** |
| `V2-102-BB-03` | Phân hoạch | method: P2 (POST); from_storage: P2 (True); get_form_data: P2 | request.method='POST', data={'title': 'Stored'}, stored_files={'f1': file1} | get_form(from_storage=True) | Đi nhánh storage: form_class nhận data={'title': 'Stored'}, initial={}, files={'f1': file1} | Đúng như kết quả mong đợi | **Pass** |
| `V2-102-BB-04` | Phân hoạch | method: P2 (POST); from_storage: P1 (False); stored_files: P2 | request.FILES={}, stored_files={'f1': file1}, _is_cleared('f1')=False | get_form(from_storage=False) | form_class nhận data=request.POST, files={'f1': file1}; request.FILES gốc không bị thay đổi | Đúng như kết quả mong đợi | **Pass** |
| `V2-102-BB-05` | Phân hoạch | method: P2 (POST); from_storage: P1 (False); stored_files: P3 (trùng khóa FILES) | request.FILES={'f1': new_file}, stored_files={'f1': old_file}, _is_cleared=False | get_form(from_storage=False) | Giữ nguyên files['f1'] == new_file, không ghi đè bởi old_file | Đúng như kết quả mong đợi | **Pass** |
| `V2-102-BB-06` | Phân hoạch | method: P2 (POST); from_storage: P1 (False); stored_files: P4 (_is_cleared=True) | request.FILES={}, stored_files={'f1': old_file}, _is_cleared('f1')=True | get_form(from_storage=False) | Không gộp 'f1' vào files (files == {}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-102-BB-07` | Phân hoạch | method: P2 (POST); from_storage: P1 (False); stored_files: P1 (None) | request.FILES={'f2': f2}, stored_files=None | get_form(from_storage=False) | Không lỗi; form_class nhận files={'f2': f2} | Đúng như kết quả mong đợi | **Pass** |
| `V2-102-BVA-01` | Biên | len(stored_files) = 0 | request.method='POST', request.FILES={}, stored_files={} | get_form(from_storage=False) | Vòng lặp 0 lần; form_class nhận files={} | Đúng như kết quả mong đợi | **Pass** |
| `V2-102-BVA-02` | Cận biên | len(stored_files) = 1 | request.method='POST', request.FILES={}, stored_files={'f1': file1}, _is_cleared=False | get_form(from_storage=False) | Vòng lặp 1 lần; form_class nhận files={'f1': file1} | Đúng như kết quả mong đợi | **Pass** |
| `V2-102-BVA-03` | Cận biên | len(stored_files) = 2 | request.method='POST', request.FILES={}, stored_files={'f1': file1, 'f2': file2}, _is_cleared=False | get_form(from_storage=False) | Vòng lặp 2 lần; form_class nhận files={'f1': file1, 'f2': file2} | Đúng như kết quả mong đợi | **Pass** |
