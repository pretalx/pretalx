# V2-015 · `AnswerCreateSerializer.validate` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/api/serializers/question.py` (dòng 355–388)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_015_AnswerCreateSerializer_validate.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``options` (khi `variant` ∈ `{CHOICES, MULTIPLE}`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``question.variant``, `trường target bắt buộc (`submission` / `speaker` / `review` theo `question.target`)`, `các trường target khác `question.target``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``options` (khi `variant` ∈ `{CHOICES, MULTIPLE}`)` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử `len(options)`: `0` (không hợp lệ), `1` (biên dưới hợp lệ) | Xét biên mạnh (OFAT) |
| ``question.variant`` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `trường target bắt buộc (`submission` / `speaker` / `review` theo `question.target`)` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `các trường target khác `question.target`` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-015-BB-08 | Cận biên | `len(options) = 0` (min-1, không hợp lệ) | Question(pk=1, variant=CHOICES, target=SUBMISSION) | `data={"question": q, "options": [], "submission": sub}` | `ValidationError({"options": "This field is required for choice or multiple-choice question."})` | Đúng như kết quả mong đợi | Pass |
| V2-015-BB-09 | Biên | `len(options) = 1` (min, hợp lệ) | Question(pk=1, variant=CHOICES, target=SUBMISSION); Option(pk=10, question_id=1) | `data={"question": q, "options": [opt1], "submission": sub}` | Trả về `data` | Đúng như kết quả mong đợi | Pass |
| V2-015-BB-10 | Cận biên | `len(options) = 2` (min+1, hợp lệ) | Question(pk=1, variant=MULTIPLE, target=SUBMISSION); Option(pk=10, question_id=1), Option(pk=11, question_id=1) | `data={"question": q, "options": [opt1, opt2], "submission": sub}` | Trả về `data` | Đúng như kết quả mong đợi | Pass |
