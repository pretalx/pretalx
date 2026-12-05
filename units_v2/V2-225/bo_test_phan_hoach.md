# V2-225 · `DedraftMixin.get_form_kwargs` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 354–358)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_225_DedraftMixin_get_form_kwargs.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.dedraft_submission``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.dedraft_submission` | P1: đối tượng submission truthy → chèn `result[self.dedraft_key] = self.dedraft_submission`; P2: `None` / falsy → giữ nguyên `result` từ lớp cha | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-225-BB-01 | `self.dedraft_submission`: P1 (truthy) | `super().get_form_kwargs()` trả về `{"initial": {}}`; `dedraft_key = "submission"`; `dedraft_submission = draft_obj` | `view.get_form_kwargs()` | `{"initial": {}, "submission": draft_obj}` | Đúng như kết quả mong đợi | Pass |
| V2-225-BB-02 | `self.dedraft_submission`: P2 (`None`) | `super().get_form_kwargs()` trả về `{"initial": {}}`; `dedraft_key = "submission"`; `dedraft_submission = None` | `view.get_form_kwargs()` | `{"initial": {}}` (không có khóa `"submission"`) | Đúng như kết quả mong đợi | Pass |
