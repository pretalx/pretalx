# V2-029 · `i18n_string` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/flow/utils.py` (dòng 43–67)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_029_i18n_string.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``data``, ``locales``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``data`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài chuỗi `data`: `""` (0 ký tự), `"a"` (1 ký tự) | Xét biên mạnh (OFAT) |
| ``locales`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử `len(locales)`: `0`, `1` | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-029-BB-06 | Biên | `len(locales) = 0` (min) | — | `i18n_string("Hi", [])` | `LazyI18nString({"en": "Hi"})` | Đúng như kết quả mong đợi | Pass |
| V2-029-BB-07 | Cận biên | `len(locales) = 1` (min+1) | — | `i18n_string("Hi", ["de"])` | `LazyI18nString` có `"en": "Hi"` và `"de"` được dịch | Đúng như kết quả mong đợi | Pass |
| V2-029-BB-08 | Biên | `len(data) = 0` (`""`) | — | `i18n_string("", ["de"])` | `LazyI18nString` có `"en": ""` và `"de"` từ `gettext("")` | Đúng như kết quả mong đợi | Pass |
| V2-029-BB-09 | Cận biên | `len(data) = 1` (`"a"`) | — | `i18n_string("a", ["de"])` | `LazyI18nString` có `"en": "a"` và `"de"` từ `gettext("a")` | Đúng như kết quả mong đợi | Pass |
