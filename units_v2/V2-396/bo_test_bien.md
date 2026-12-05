# V2-396 · `Submission.signup_places_left` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 724–728)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_396_Submission_signup_places_left.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.effective_signup_capacity``, ``self.confirmed_signup_count``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.effective_signup_capacity`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `capacity = 0`, `capacity = 1` | Xét biên mạnh (OFAT) |
| ``self.confirmed_signup_count`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `count = capacity - 1`, `count = capacity`, `count = capacity + 1` | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-396-BB-05 | Biên | `capacity = 0`, `confirmed_signup_count = 0` (biên dưới sức chứa) | — | `effective_signup_capacity=0`, `confirmed_signup_count=0` | `0` | Đúng như kết quả mong đợi | Pass |
| V2-396-BB-06 | Cận biên | `capacity = 1`, `confirmed_signup_count = 0` (`min + 1`) | — | `effective_signup_capacity=1`, `confirmed_signup_count=0` | `1` | Đúng như kết quả mong đợi | Pass |
| V2-396-BB-07 | Biên | `confirmed_signup_count == capacity` (`10`) | `effective_signup_capacity=10` | `confirmed_signup_count=10` | `0` | Đúng như kết quả mong đợi | Pass |
| V2-396-BB-08 | Cận biên | `confirmed_signup_count = capacity - 1` (`9`) | `effective_signup_capacity=10` | `confirmed_signup_count=9` | `1` | Đúng như kết quả mong đợi | Pass |
| V2-396-BB-09 | Cận biên | `confirmed_signup_count = capacity + 1` (`11`) | `effective_signup_capacity=10` | `confirmed_signup_count=11` | `0` | Đúng như kết quả mong đợi | Pass |
