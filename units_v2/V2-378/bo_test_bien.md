# V2-378 · `annotate_requires_signup` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 218–236)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_378_annotate_requires_signup.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``target``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``queryset.query.annotations``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``target`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài chuỗi `target`: 0 (`""`, biên dưới), 1 (`"s"`, cận biên) | Xét biên mạnh (OFAT) |
| ``queryset.query.annotations`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-378-BB-04 | Biên | `len(target) = 0` (`""`, biên dưới chuỗi rỗng) | `queryset.query.annotations = {}` | `annotate_requires_signup(queryset, target="")` | `prefix = ""`, các khóa `When` không có tiền tố (`attendee_signup_required`, ...) | Đúng như kết quả mong đợi | Pass |
| V2-378-BB-05 | Cận biên | `len(target) = 1` (`"s"`, min + 1) | `queryset.query.annotations = {}` | `annotate_requires_signup(queryset, target="s")` | `prefix = "s__"`, các khóa `When` có tiền tố `"s__"` (`s__attendee_signup_required`, ...) | Đúng như kết quả mong đợi | Pass |
