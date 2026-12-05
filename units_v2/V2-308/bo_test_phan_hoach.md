# V2-308 · `ReviewerForProposalForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/forms/review.py` (dòng 82–96)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_308_ReviewerForProposalForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.submissions``, ``self.review_mapping["submission_to_assigned_reviewers"]``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.submissions``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.submissions` | P1: rỗng (`[]`) → không tạo field nào; P2: không rỗng (≥ 1 submission) → tạo 1 `MultipleChoiceField` cho mỗi submission | không có | số lượng phần tử `len(self.submissions)`: 0 (biên 0 lần lặp), 1 (cận biên 1 lần lặp), 2 (cận biên nhiều lần lặp) |
| `self.review_mapping["submission_to_assigned_reviewers"]` | P1: có khóa `submission.id` → `field.initial` lấy danh sách đã phân công; P2: không có khóa `submission.id` → `field.initial == []` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-308-BB-01 | `self.submissions`: P1 (`[]`) | `submissions=[]`, `review_mapping={"submission_to_assigned_reviewers": {}}` | `ReviewerForProposalForm.__init__(form)` | `form._review_choices_by_track == {}` và `form.fields == {}` | Đúng như kết quả mong đợi | Pass |
| V2-308-BB-02 | `self.submissions`: P2; `review_mapping`: P1 (có khóa) | `submissions=[S1(id=10, code="SUB1", title="Talk 1", track="T1")]`, `review_mapping` có `10: [101, 102]` | `ReviewerForProposalForm.__init__(form)` | `form.fields["SUB1"]` là `MultipleChoiceField` có `initial=[101, 102]`, `label="Talk 1"`, `required=False`, `widget` là `EnhancedSelectMultiple`, `choices` đúng theo track `"T1"` | Đúng như kết quả mong đợi | Pass |
| V2-308-BB-03 | `self.submissions`: P2; `review_mapping`: P2 (không có khóa) | `submissions=[S2(id=20, code="SUB2", title="Talk 2", track="T2")]`, `review_mapping` không có khóa `20` | `ReviewerForProposalForm.__init__(form)` | `form.fields["SUB2"]` có `initial == []`, `label="Talk 2"`, `required=False` | Đúng như kết quả mong đợi | Pass |
