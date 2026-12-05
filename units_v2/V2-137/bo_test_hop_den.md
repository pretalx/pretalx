# Bộ kiểm thử Hộp đen hợp nhất — V2-137 (`SubmissionViewSet.get_unversioned_serializer_class`)

- **File nguồn:** `src/pretalx/api/views/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_137_SubmissionViewSet_get_unversioned_serializer_class.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.can_change_submissions`, `self.is_orga`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.can_change_submissions` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True; P2: False | Không áp dụng | không có biên số (bool) – chỉ phân hoạch |
| `self.is_orga` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True; P2: False | Không áp dụng | không có biên số (bool) – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-137-BB-01` | Phân hoạch | can_change_submissions: P1 (True); is_orga: P1 (True) | self = SimpleNamespace(can_change_submissions=True, is_orga=True) | SubmissionViewSet.get_unversioned_serializer_class(self) | SubmissionOrgaSerializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-137-BB-02` | Phân hoạch | can_change_submissions: P1 (True); is_orga: P2 (False) | self = SimpleNamespace(can_change_submissions=True, is_orga=False) | SubmissionViewSet.get_unversioned_serializer_class(self) | SubmissionOrgaSerializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-137-BB-03` | Phân hoạch | can_change_submissions: P2 (False); is_orga: P1 (True) | self = SimpleNamespace(can_change_submissions=False, is_orga=True) | SubmissionViewSet.get_unversioned_serializer_class(self) | SubmissionReviewerSerializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-137-BB-04` | Phân hoạch | can_change_submissions: P2 (False); is_orga: P2 (False) | self = SimpleNamespace(can_change_submissions=False, is_orga=False) | SubmissionViewSet.get_unversioned_serializer_class(self) | SubmissionSerializer | Đúng như kết quả mong đợi | **Pass** |
