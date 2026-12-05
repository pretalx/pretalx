# Bộ kiểm thử Hộp đen hợp nhất — V2-102 (`FormFlowStep.get_form`)

- **File nguồn:** `src/pretalx/cfp/flow/base.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_102_FormFlowStep_get_form.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.get_files() (stored_files)` — Kiểu/bước: `collection / int (ε = 1 phần tử)`, `nom`: `kích thước giữa miền hợp lệ`, Biên & cận biên: số phần tử stored_files trong nhánh POST: 0 (biên), 1, 2 (cận biên).
  - ``self.get_files()` (`stored_files`)` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử `stored_files` trong nhánh POST: 0 (biên), 1, 2 (cận biên).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `from_storage`, `self.request.method`, `self.get_form_data()`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `from_storage` | bool | Norm (mặc định hợp lệ) | P1: False; P2: True | — | Không có biên số – chỉ phân hoạch |
| `self.request.method` | int / miền có thứ tự | Norm (mặc định hợp lệ) | P1: "GET"; P2: "POST" (khác "GET") | — | Không có biên số – chỉ phân hoạch |
| `self.get_form_data()` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None / {} (rỗng); P2: dict có dữ liệu | — | Không có biên số – chỉ phân hoạch |
| `self.get_files() (stored_files)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None / {} (rỗng); P2: có phần tử chưa tồn tại trong FILES và chưa bị clear; P3: có phần tử trùng khóa trong FILES; P4: có phần tử bị _is_cleared(key)=True | — | số phần tử stored_files trong nhánh POST: 0 (biên), 1, 2 (cận biên) |
| ``self.get_files()` (`stored_files`)` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số phần tử `stored_files` trong nhánh POST: 0 (biên), 1, 2 (cận biên) |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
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
