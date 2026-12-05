# Bộ kiểm thử Hộp đen hợp nhất — V2-140 (`InfoStep.is_valid`)

- **File nguồn:** `src/pretalx/cfp/flow/steps.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_140_InfoStep_is_valid.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.request.POST` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số khóa trong `POST`: 0 (biên dưới), 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `super().is_valid()`, `self._resources_enabled`, `self.resource_formset.is_valid()`, `self.set_formset_files(formset)`, `self._resources_required & _formset_has_resources`, ``self._resources_required` & `_formset_has_resources``.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `super().is_valid()` | bool | Norm (mặc định hợp lệ) | P1: True; P2: False | — | Không có biên số – chỉ phân hoạch |
| `self._resources_enabled` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: False → trả về form_valid ngay; P2: True → kiểm tra formset tài nguyên | — | Không có biên số – chỉ phân hoạch |
| `self.resource_formset.is_valid()` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True; P2: False | — | Không có biên số – chỉ phân hoạch |
| `self.request.POST` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: không có khóa "resource-"; P2: có khóa "resource-" lẫn khóa khác → chỉ lưu khóa "resource-" | — | số khóa trong `POST`: 0 (biên dưới), 1, 2 |
| `self.set_formset_files(formset)` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: chạy bình thường; P2: ném ValidationError → formset_valid = False | — | Không có biên số – chỉ phân hoạch |
| `self._resources_required & _formset_has_resources` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: required=False; P2: required=True, has=True; P3: required=True, has=False → thêm lỗi "Please add at least one resource." | — | kiểu bool – không có biên |
| ``self._resources_required` & `_formset_has_resources`` | int / số lượng phần tử | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-140-BB-01` | Phân hoạch | _resources_enabled: P1 (False), super().is_valid(): P1 (True) | super().is_valid()=True, _resources_enabled=False | step.is_valid() | Trả về True; không ghi cfp_session["data"]["info__resources"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-140-BB-02` | Phân hoạch | _resources_enabled: P1 (False), super().is_valid(): P2 (False) | super().is_valid()=False, _resources_enabled=False | step.is_valid() | Trả về False | Đúng như kết quả mong đợi | **Pass** |
| `V2-140-BB-03` | Phân hoạch | _resources_enabled: P2, formset.is_valid(): P1, POST: P2, set_formset_files: P1, required/has: P2 | form_valid=True, formset_valid=True, POST={"resource-0-link": "https://a", "title": "x"}, required=True, has_resources=True | step.is_valid() | Trả về True; info__resources == {"resource-0-link": "https://a"}; non_form_errors rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-140-BB-04` | Phân hoạch | set_formset_files: P2 (ValidationError) | form_valid=True, formset_valid=True, set_formset_files ném ValidationError("bad"), required=True, has_resources=False | step.is_valid() | Trả về False; không thêm lỗi "Please add at least one resource." | Đúng như kết quả mong đợi | **Pass** |
| `V2-140-BB-05` | Phân hoạch | required/has: P3 (required=True, has=False) | form_valid=True, formset_valid=True, required=True, has_resources=False | step.is_valid() | Trả về False; non_form_errors chứa "Please add at least one resource." | Đúng như kết quả mong đợi | **Pass** |
| `V2-140-BB-06` | Phân hoạch | super().is_valid(): P2 (False), formset: P1, required: P1 (False) | form_valid=False, formset_valid=True, required=False | step.is_valid() | Trả về False (False and True) | Đúng như kết quả mong đợi | **Pass** |
| `V2-140-BB-07` | Biên | len(request.POST) = 0 (min, vòng lặp lọc 0 phần tử) | _resources_enabled=True, POST={}, form_valid=True, formset_valid=True, required=False | step.is_valid() | Trả về True; cfp_session["data"]["info__resources"] == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-140-BB-08` | Cận biên | len(request.POST) = 1 (min+1, 1 khóa "resource-0-desc") | _resources_enabled=True, POST={"resource-0-desc": "slides"}, required=False | step.is_valid() | Trả về True; info__resources == {"resource-0-desc": "slides"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-140-BB-09` | Cận biên | len(request.POST) = 2 (min+2, 1 khóa "resource-" + 1 khóa khác) | _resources_enabled=True, POST={"resource-0-desc": "slides", "other": "ignore"}, required=False | step.is_valid() | Trả về True; info__resources == {"resource-0-desc": "slides"} | Đúng như kết quả mong đợi | **Pass** |
