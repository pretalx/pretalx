# V2-381 · `replace_question_options` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/question.py` (dòng 30–39)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_381_replace_question_options.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``options_data``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``question``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``options_data`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `options_data`: 0 (biên dưới), 1 (cận biên), 2 (nhiều phần tử) | Xét biên mạnh (OFAT) |
| ``question`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-381-BB-04 | Biên | `len(options_data) = 0` (biên dưới vòng lặp) | `transaction.atomic` được stub | `options_data=[]` | Gọi `delete()` 1 lần, `create()` 0 lần | Đúng như kết quả mong đợi | Pass |
| V2-381-BB-05 | Cận biên | `len(options_data) = 1` (min + 1) | `transaction.atomic` được stub | `options_data=[{"answer": "A"}]` | Gọi `delete()` 1 lần, `create(answer="A")` 1 lần | Đúng như kết quả mong đợi | Pass |
| V2-381-BB-06 | Cận biên | `len(options_data) = 2` (min + 2) | `transaction.atomic` được stub | `options_data=[{"answer": "A"}, {"answer": "B"}]` | Gọi `delete()` 1 lần, `create` 2 lần theo đúng thứ tự `"A"`, `"B"` | Đúng như kết quả mong đợi | Pass |
