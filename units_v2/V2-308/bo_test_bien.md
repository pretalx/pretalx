# V2-308 · `ReviewerForProposalForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/forms/review.py` (dòng 82–96)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_308_ReviewerForProposalForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.submissions``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.review_mapping["submission_to_assigned_reviewers"]``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.submissions`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lượng phần tử `len(self.submissions)`: 0 (biên 0 lần lặp), 1 (cận biên 1 lần lặp), 2 (cận biên nhiều lần lặp) | Xét biên mạnh (OFAT) |
| ``self.review_mapping["submission_to_assigned_reviewers"]`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-308-BB-04 | Biên | `len(self.submissions) = 0` (0 lần lặp) | `submissions=[]` | `ReviewerForProposalForm.__init__(form)` | `len(form.fields) == 0` | Đúng như kết quả mong đợi | Pass |
| V2-308-BB-05 | Cận biên | `len(self.submissions) = 1` (1 lần lặp) | `submissions=[S1]` | `ReviewerForProposalForm.__init__(form)` | `list(form.fields.keys()) == ["SUB1"]` | Đúng như kết quả mong đợi | Pass |
| V2-308-BB-06 | Cận biên | `len(self.submissions) = 2` (2 lần lặp) | `submissions=[S1, S2]` | `ReviewerForProposalForm.__init__(form)` | `list(form.fields.keys()) == ["SUB1", "SUB2"]` | Đúng như kết quả mong đợi | Pass |
