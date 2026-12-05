# V2-192 · `question_answer_summary` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/queries/question.py` (dòng 211–241)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_192_question_answer_summary.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``question.answers` (sau lọc theo `talks`, `speakers`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``question.variant``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``question.answers` (sau lọc theo `talks`, `speakers`)` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lượng câu trả lời trong nhánh `FILE`: `0`, `1`, `2` | Xét biên mạnh (OFAT) |
| ``question.variant`` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-192-BB-06 | Biên | `len(answers) == 0` (min, nhánh `FILE`) | `question.variant = QuestionVariant.FILE`, `answers = []` | `question_answer_summary(question=q, talks=t, speakers=s)` | `answer_count == 0`, `grouped_answers == []` | Đúng như kết quả mong đợi | Pass |
| V2-192-BB-07 | Cận biên | `len(answers) == 1` (min+1, nhánh `FILE`) | `question.variant = QuestionVariant.FILE`, `answers = [a1]` | `question_answer_summary(question=q, talks=t, speakers=s)` | `answer_count == 1`, `grouped_answers == [{"answer": a1, "count": 1}]` | Đúng như kết quả mong đợi | Pass |
| V2-192-BB-08 | Cận biên | `len(answers) == 2` (vòng lặp > 1 phần tử, nhánh `FILE`) | `question.variant = QuestionVariant.FILE`, `answers = [a1, a2]` | `question_answer_summary(question=q, talks=t, speakers=s)` | `answer_count == 2`, `grouped_answers == [{"answer": a1, "count": 1}, {"answer": a2, "count": 1}]` | Đúng như kết quả mong đợi | Pass |
