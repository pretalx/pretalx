# Bộ kiểm thử Hộp đen hợp nhất — V2-078 (`markdown_engine`)

- **File nguồn:** `src/pretalx/common/templatetags/rich_text.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_078_markdown_engine.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `lines của BreaklessListPreprocessor.run(lines)` — Kiểu/bước: `collection / int (ε = 1 phần tử)`, `nom`: `kích thước giữa miền hợp lệ`, Biên & cận biên: Số dòng lines: 0, 1, 2; Số khoảng trắng thụt lề đầu dòng LIST_INTERRUPT_RE: 0, 3 (khớp), 4 (không khớp).
  - ``lines` của `BreaklessListPreprocessor.run(lines)`` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: Số dòng `lines`: 0, 1, 2; Số khoảng trắng thụt lề đầu dòng `LIST_INTERRUPT_RE`: 0, 3 (khớp), 4 (không khớp).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `Lời gọi markdown_engine()`, `text truyền vào engine.reset().convert(text)`, `Lời gọi `markdown_engine()``, ``text` truyền vào `engine.reset().convert(text)``.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `Lời gọi markdown_engine()` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: Gọi lần đầu (sau cache_clear()) → khởi tạo markdown.Markdown kèm các extension; P2: Gọi lại → trả về cùng instance được cache | không có | không có biên số |
| `lines của BreaklessListPreprocessor.run(lines)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: Danh sách rỗng []; P2: Dòng thường theo sau bởi 1 mục list (- a, * a, + a, 1. a) → chèn "" trước mục đầu; P3: Nhiều mục list liên tiếp → chỉ chèn 1 "" trước mục đầu; P4: Danh sách ngắt bởi dòng trống/khoảng trắng rồi có danh sách mới → reset và chèn "" cho danh sách mới; P5: Dòng thường không phải list → giữ nguyên | không có | Số dòng lines: 0, 1, 2; Số khoảng trắng thụt lề đầu dòng LIST_INTERRUPT_RE: 0, 3 (khớp), 4 (không khớp) |
| `text truyền vào engine.reset().convert(text)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: Cú pháp gạch ngang ~~text~~ → <del>text</del>; P2: Danh sách không có dòng trống phía trước → sinh <ul><li>...</li></ul> | không có | không có biên số |
| ``lines` của `BreaklessListPreprocessor.run(lines)`` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | Số dòng `lines`: 0, 1, 2; Số khoảng trắng thụt lề đầu dòng `LIST_INTERRUPT_RE`: 0, 3 (khớp), 4 (không khớp) |
| `Lời gọi `markdown_engine()`` | int / miền có thứ tự | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |
| ``text` truyền vào `engine.reset().convert(text)`` | int / số lượng phần tử | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-078-BB-01` | Phân hoạch | markdown_engine(): P1, P2 | Đã gọi markdown_engine.cache_clear() | e1 = markdown_engine(); e2 = markdown_engine() | e1 is e2, strikethrough có trong inlinePatterns, breakless_lists có trong preprocessors | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-02` | Phân hoạch | lines: P1 (rỗng) | Lấy preprocessor breakless_lists từ markdown_engine() | pp.run([]) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-03` | Phân hoạch | lines: P2, P3 (đoạn văn + nhiều mục list liên tiếp) | Lấy preprocessor breakless_lists | pp.run(["Intro", "- a", "- b"]) | ["Intro", "", "- a", "- b"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-04` | Phân hoạch | lines: P4 (dòng trống reset trạng thái giữa 2 danh sách) | Lấy preprocessor breakless_lists | pp.run(["- a", "   ", "1. b"]) | ["", "- a", "   ", "", "1. b"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-05` | Phân hoạch | lines: P5 (chỉ văn bản thường) | Lấy preprocessor breakless_lists | pp.run(["Hello", "World"]) | ["Hello", "World"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-06` | Phân hoạch | text: P1, P2 (strikethrough + breakless list) | engine = markdown_engine() | engine.reset().convert("~~old~~\n- item1\n- item2") | HTML chứa <del>old</del> và <ul> với <li>item1</li>, <li>item2</li> | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-07` | Biên | len(lines) = 0 (min, P1) | Preprocessor breakless_lists | pp.run([]) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-08` | Cận biên | len(lines) = 1 (min+1, 1 mục list) | Preprocessor breakless_lists | pp.run(["- a"]) | ["", "- a"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-09` | Cận biên | len(lines) = 2 (2 mục list liên tiếp) | Preprocessor breakless_lists | pp.run(["- a", "- b"]) | ["", "- a", "- b"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-10` | Biên | Thụt lề 0 khoảng trắng (^ {0,3}, min khớp) | Preprocessor breakless_lists | pp.run(["Intro", "- a"]) | ["Intro", "", "- a"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-11` | Biên | Thụt lề 3 khoảng trắng (^ {0,3}, max khớp) | Preprocessor breakless_lists | pp.run(["Intro", "   - a"]) | ["Intro", "", "   - a"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-12` | Cận biên | Thụt lề 4 khoảng trắng (max+1, không khớp LIST_INTERRUPT_RE) | Preprocessor breakless_lists | pp.run(["Intro", "    - a"]) | ["Intro", "    - a"] | Đúng như kết quả mong đợi | **Pass** |
