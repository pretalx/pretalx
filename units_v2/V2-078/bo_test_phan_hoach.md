# V2-078 · `markdown_engine` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/templatetags/rich_text.py` (dòng 278–339)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_078_markdown_engine.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``lines` của `BreaklessListPreprocessor.run(lines)``, `Lời gọi `markdown_engine()``, ``text` truyền vào `engine.reset().convert(text)``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``lines` của `BreaklessListPreprocessor.run(lines)``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Lời gọi `markdown_engine()` | P1: Gọi lần đầu (sau `cache_clear()`) → khởi tạo `markdown.Markdown` kèm các extension; P2: Gọi lại → trả về cùng instance được cache | không có | không có biên số |
| `lines` của `BreaklessListPreprocessor.run(lines)` | P1: Danh sách rỗng `[]`; P2: Dòng thường theo sau bởi 1 mục list (`- a`, `* a`, `+ a`, `1. a`) → chèn `""` trước mục đầu; P3: Nhiều mục list liên tiếp → chỉ chèn 1 `""` trước mục đầu; P4: Danh sách ngắt bởi dòng trống/khoảng trắng rồi có danh sách mới → reset và chèn `""` cho danh sách mới; P5: Dòng thường không phải list → giữ nguyên | không có | Số dòng `lines`: 0, 1, 2; Số khoảng trắng thụt lề đầu dòng `LIST_INTERRUPT_RE`: 0, 3 (khớp), 4 (không khớp) |
| `text` truyền vào `engine.reset().convert(text)` | P1: Cú pháp gạch ngang `~~text~~` → `<del>text</del>`; P2: Danh sách không có dòng trống phía trước → sinh `<ul><li>...</li></ul>` | không có | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-078-BB-01 | `markdown_engine()`: P1, P2 | Đã gọi `markdown_engine.cache_clear()` | `e1 = markdown_engine(); e2 = markdown_engine()` | `e1 is e2`, `strikethrough` có trong `inlinePatterns`, `breakless_lists` có trong `preprocessors` | Đúng như kết quả mong đợi | Pass |
| V2-078-BB-02 | `lines`: P1 (rỗng) | Lấy preprocessor `breakless_lists` từ `markdown_engine()` | `pp.run([])` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-078-BB-03 | `lines`: P2, P3 (đoạn văn + nhiều mục list liên tiếp) | Lấy preprocessor `breakless_lists` | `pp.run(["Intro", "- a", "- b"])` | `["Intro", "", "- a", "- b"]` | Đúng như kết quả mong đợi | Pass |
| V2-078-BB-04 | `lines`: P4 (dòng trống reset trạng thái giữa 2 danh sách) | Lấy preprocessor `breakless_lists` | `pp.run(["- a", "   ", "1. b"])` | `["", "- a", "   ", "", "1. b"]` | Đúng như kết quả mong đợi | Pass |
| V2-078-BB-05 | `lines`: P5 (chỉ văn bản thường) | Lấy preprocessor `breakless_lists` | `pp.run(["Hello", "World"])` | `["Hello", "World"]` | Đúng như kết quả mong đợi | Pass |
| V2-078-BB-06 | `text`: P1, P2 (strikethrough + breakless list) | `engine = markdown_engine()` | `engine.reset().convert("~~old~~\n- item1\n- item2")` | HTML chứa `<del>old</del>` và `<ul>` với `<li>item1</li>`, `<li>item2</li>` | Đúng như kết quả mong đợi | Pass |
