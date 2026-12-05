# V2-235 · `check_postgres_version_deploy` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/checks.py` (dòng 219–222)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_235_check_postgres_version_deploy.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``app_configs``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``app_configs`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài danh sách `app_configs`: 0 (`[]`, biên) vs 1 (`[cfg1]`, cận biên) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-235-BVA-01 | Biên | `len(app_configs) = 0` (`[]`) | `_postgres_version_messages()` trả về `["W007"]` | `check_postgres_version_deploy([])` | Trả về `["W007"]` | Đúng như kết quả mong đợi | Pass |
| V2-235-BVA-02 | Cận biên | `len(app_configs) = 1` (`[cfg1]`) | `_postgres_version_messages()` trả về `["W007"]` | `check_postgres_version_deploy(["cfg1"])` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
