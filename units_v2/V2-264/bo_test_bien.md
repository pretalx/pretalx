# V2-264 · `QuestionColumnMixin.get_questions` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/table.py` (dòng 35–38)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_264_QuestionColumnMixin_get_questions.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``user``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``event``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``user`` | int / miền có thứ tự (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `user.pk` (`int`): `0` (biên dưới falsy), `1` (cận biên dưới truthy) | Xét biên mạnh (OFAT) |
| ``event`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-264-BB-05 | Biên | `user.pk = 0` (biên dưới falsy) | Lớp con có `question_target = "submission"` | `get_questions(event, User(pk=0))` | `[]` (không gọi `questions_for_user`) | Đúng như kết quả mong đợi | Pass |
| V2-264-BB-06 | Cận biên | `user.pk = 1` (cận biên dưới truthy) | Lớp con có `question_target = "submission"`, `questions_for_user` stubbed | `get_questions(event, User(pk=1))` | Gọi `questions_for_user(event, user).filter(target="submission")` và trả về kết quả | Đúng như kết quả mong đợi | Pass |
