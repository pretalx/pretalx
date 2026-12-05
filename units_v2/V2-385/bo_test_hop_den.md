# Bộ kiểm thử Hộp đen hợp nhất — V2-385 (`SubmissionInfoForm.clean_tags`)

- **File nguồn:** `src/pretalx/submission/interfaces/forms/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_385_SubmissionInfoForm_clean_tags.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.cleaned_data.get("tags")`, `self.instance._state.adding`, `self.instance.tags.filter(is_public=False)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.cleaned_data.get("tags")` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: thiếu khóa / None / rỗng []; P2: có >= 1 tag | - | không có biên số – chỉ phân hoạch |
| `self.instance._state.adding` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (bản ghi mới); P2: False (bản ghi đã lưu) | - | không có biên số – chỉ phân hoạch (bool) |
| `self.instance.tags.filter(is_public=False)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: rỗng []; P2: có >= 1 tag nội bộ | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-385-BB-01` | Phân hoạch | cleaned_data: P1; adding: P1 | cleaned_data = {}, adding = True | SubmissionInfoForm.clean_tags(form) | set(), không gọi instance.tags.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-385-BB-02` | Phân hoạch | cleaned_data: P2; adding: P1 | cleaned_data = {"tags": ["pub1"]}, adding = True | SubmissionInfoForm.clean_tags(form) | {"pub1"}, không gọi instance.tags.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-385-BB-03` | Phân hoạch | cleaned_data: P1; adding: P2; private tags: P2 | cleaned_data = {"tags": None}, adding = False, filter(is_public=False) trả ["priv1"] | SubmissionInfoForm.clean_tags(form) | {"priv1"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-385-BB-04` | Phân hoạch | cleaned_data: P2; adding: P2; private tags: P1 | cleaned_data = {"tags": ["pub1"]}, adding = False, filter(is_public=False) trả [] | SubmissionInfoForm.clean_tags(form) | {"pub1"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-385-BB-05` | Phân hoạch | cleaned_data: P2; adding: P2; private tags: P2 | cleaned_data = {"tags": ["pub1", "shared"]}, adding = False, filter(is_public=False) trả ["priv1", "shared"] | SubmissionInfoForm.clean_tags(form) | {"pub1", "priv1", "shared"} | Đúng như kết quả mong đợi | **Pass** |
