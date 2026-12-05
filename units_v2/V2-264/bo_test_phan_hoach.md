# V2-264 · `QuestionColumnMixin.get_questions` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/table.py` (dòng 35–38)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_264_QuestionColumnMixin_get_questions.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``user``, ``event``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``user``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `event` | P1: đối tượng `event` hợp lệ (truthy); P2: `None` (falsy) → `[]` | không có | không có biên số – chỉ phân hoạch |
| `user` | P1: đối tượng có `user.pk` truthy (≥1); P2: `None` → `[]`; P3: đối tượng có `user.pk` falsy (`None`/`0`) → `[]` | không có | `user.pk` (`int`): `0` (biên dưới falsy), `1` (cận biên dưới truthy) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-264-BB-01 | `event`: P2; `user`: P1 | Lớp con có `question_target = "submission"` | `get_questions(None, User(pk=5))` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-264-BB-02 | `event`: P1; `user`: P2 | Lớp con có `question_target = "submission"` | `get_questions(event, None)` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-264-BB-03 | `event`: P1; `user`: P3 | Lớp con có `question_target = "submission"` | `get_questions(event, User(pk=None))` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-264-BB-04 | `event`: P1; `user`: P1 | Lớp con có `question_target = "speaker"`, `questions_for_user` stubbed | `get_questions(event, User(pk=5))` | Kết quả từ `questions_for_user(event, user).filter(target="speaker")` | Đúng như kết quả mong đợi | Pass |
