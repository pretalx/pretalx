# V2-078 · `markdown_engine` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/templatetags/rich_text.py` (dòng 278–339)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_078_markdown_engine.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``lines` của `BreaklessListPreprocessor.run(lines)``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `Lời gọi `markdown_engine()``, ``text` truyền vào `engine.reset().convert(text)``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``lines` của `BreaklessListPreprocessor.run(lines)`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | Số dòng `lines`: 0, 1, 2; Số khoảng trắng thụt lề đầu dòng `LIST_INTERRUPT_RE`: 0, 3 (khớp), 4 (không khớp) | Xét biên mạnh (OFAT) |
| `Lời gọi `markdown_engine()`` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``text` truyền vào `engine.reset().convert(text)`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-078-BB-07 | Biên | `len(lines)` = 0 (min, P1) | Preprocessor `breakless_lists` | `pp.run([])` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-078-BB-08 | Cận biên | `len(lines)` = 1 (min+1, 1 mục list) | Preprocessor `breakless_lists` | `pp.run(["- a"])` | `["", "- a"]` | Đúng như kết quả mong đợi | Pass |
| V2-078-BB-09 | Cận biên | `len(lines)` = 2 (2 mục list liên tiếp) | Preprocessor `breakless_lists` | `pp.run(["- a", "- b"])` | `["", "- a", "- b"]` | Đúng như kết quả mong đợi | Pass |
| V2-078-BB-10 | Biên | Thụt lề 0 khoảng trắng (`^ {0,3}`, min khớp) | Preprocessor `breakless_lists` | `pp.run(["Intro", "- a"])` | `["Intro", "", "- a"]` | Đúng như kết quả mong đợi | Pass |
| V2-078-BB-11 | Biên | Thụt lề 3 khoảng trắng (`^ {0,3}`, max khớp) | Preprocessor `breakless_lists` | `pp.run(["Intro", "   - a"])` | `["Intro", "", "   - a"]` | Đúng như kết quả mong đợi | Pass |
| V2-078-BB-12 | Cận biên | Thụt lề 4 khoảng trắng (`max+1`, không khớp `LIST_INTERRUPT_RE`) | Preprocessor `breakless_lists` | `pp.run(["Intro", "    - a"])` | `["Intro", "    - a"]` | Đúng như kết quả mong đợi | Pass |
