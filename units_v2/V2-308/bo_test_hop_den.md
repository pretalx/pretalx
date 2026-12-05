# Bộ kiểm thử Hộp đen hợp nhất — V2-308 (`ReviewerForProposalForm.__init__`)

- **File nguồn:** `src/pretalx/orga/forms/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_308_ReviewerForProposalForm___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.submissions` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lượng phần tử `len(self.submissions)`: 0 (biên 0 lần lặp), 1 (cận biên 1 lần lặp), 2 (cận biên nhiều lần lặp).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.review_mapping["submission_to_assigned_reviewers"]`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.submissions` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng ([]) → không tạo field nào; P2: không rỗng (≥ 1 submission) → tạo 1 MultipleChoiceField cho mỗi submission | không có | số lượng phần tử `len(self.submissions)`: 0 (biên 0 lần lặp), 1 (cận biên 1 lần lặp), 2 (cận biên nhiều lần lặp) |
| `self.review_mapping["submission_to_assigned_reviewers"]` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có khóa submission.id → field.initial lấy danh sách đã phân công; P2: không có khóa submission.id → field.initial == [] | không có | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-308-BB-01` | Phân hoạch | self.submissions: P1 ([]) | submissions=[], review_mapping={"submission_to_assigned_reviewers": {}} | ReviewerForProposalForm.__init__(form) | form._review_choices_by_track == {} và form.fields == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-308-BB-02` | Phân hoạch | self.submissions: P2; review_mapping: P1 (có khóa) | submissions=[S1(id=10, code="SUB1", title="Talk 1", track="T1")], review_mapping có 10: [101, 102] | ReviewerForProposalForm.__init__(form) | form.fields["SUB1"] là MultipleChoiceField có initial=[101, 102], label="Talk 1", required=False, widget là EnhancedSelectMultiple, choices đúng theo track "T1" | Đúng như kết quả mong đợi | **Pass** |
| `V2-308-BB-03` | Phân hoạch | self.submissions: P2; review_mapping: P2 (không có khóa) | submissions=[S2(id=20, code="SUB2", title="Talk 2", track="T2")], review_mapping không có khóa 20 | ReviewerForProposalForm.__init__(form) | form.fields["SUB2"] có initial == [], label="Talk 2", required=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-308-BB-04` | Biên | len(self.submissions) = 0 (0 lần lặp) | submissions=[] | ReviewerForProposalForm.__init__(form) | len(form.fields) == 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-308-BB-05` | Cận biên | len(self.submissions) = 1 (1 lần lặp) | submissions=[S1] | ReviewerForProposalForm.__init__(form) | list(form.fields.keys()) == ["SUB1"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-308-BB-06` | Cận biên | len(self.submissions) = 2 (2 lần lặp) | submissions=[S1, S2] | ReviewerForProposalForm.__init__(form) | list(form.fields.keys()) == ["SUB1", "SUB2"] | Đúng như kết quả mong đợi | **Pass** |
