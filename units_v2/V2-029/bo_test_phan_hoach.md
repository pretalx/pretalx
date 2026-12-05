# V2-029 · `i18n_string` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/flow/utils.py` (dòng 43–67)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_029_i18n_string.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``data``, ``locales``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``data``, ``locales``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `data` | P1: `LazyI18nString`; P2: `Promise` (`gettext_lazy`); P3: `str`; P4: `dict` (có sẵn bản dịch một phần hoặc đầy đủ); P5: kiểu khác (`None`, `int`) | — | độ dài chuỗi `data`: `""` (0 ký tự), `"a"` (1 ký tự) |
| `locales` | P1: rỗng `[]`; P2: chỉ chứa `"en"`; P3: chứa locale khác `"en"` chưa có trong `data`; P4: chứa locale khác `"en"` đã có trong `data` | — | số phần tử `len(locales)`: `0`, `1` |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-029-BB-01 | `data`: P1 | `s = LazyI18nString({"en": "Hi"})` | `i18n_string(s, ["en", "de"])` | Trả về chính đối tượng `s` | Đúng như kết quả mong đợi | Pass |
| V2-029-BB-02 | `data`: P2; `locales`: P3 | `gettext_lazy("Hello")` | `i18n_string(gettext_lazy("Hello"), ["en", "de"])` | `LazyI18nString` có `data["en"] == "Hello"` và `data["de"]` được dịch từ `"Hello"` | Đúng như kết quả mong đợi | Pass |
| V2-029-BB-03 | `data`: P3; `locales`: P3 | — | `i18n_string("Title", ["en", "fr"])` | `LazyI18nString` có `"en": "Title"` và `"fr"` được dịch | Đúng như kết quả mong đợi | Pass |
| V2-029-BB-04 | `data`: P4; `locales`: P3 & P4 | `src = {"en": "Hi", "de": "Hallo"}` | `i18n_string(src, ["en", "de", "fr"])` | Giữ nguyên `"de": "Hallo"`, điền `"fr"`, không làm thay đổi `src` gốc | Đúng như kết quả mong đợi | Pass |
| V2-029-BB-05 | `data`: P5 (`None`); `locales`: P2 | — | `i18n_string(None, ["en"])` | `LazyI18nString({"en": ""})` | Đúng như kết quả mong đợi | Pass |
