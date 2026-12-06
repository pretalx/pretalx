# Kiểm thử Hộp đen hợp nhất — V2-078 (`markdown_engine`)

- **File nguồn:** `src/pretalx/common/templatetags/rich_text.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_078_markdown_engine.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số dòng danh sách đầu vào (`lines`) | Số lượng phần tử (bước nhảy 1) | 3 dòng | 0 (không thể < 0), 1, 2 |
| Số khoảng trắng thụt lề đầu dòng mục danh sách | Số nguyên (bước nhảy 1) | 1 khoảng trắng | 0 (tối thiểu khớp; không thể < 0), 1, 2, 3 (tối đa khớp), 4 (không khớp) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Lời gọi `markdown_engine()`, Văn bản đầu vào cho `convert` (`text`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Lời gọi `markdown_engine()` | P1: Gọi lần đầu (sau `cache_clear()`) → khởi tạo `markdown.Markdown` kèm các extension; P2: Gọi lại → trả về cùng instance được cache | không có |
| Danh sách dòng đầu vào (`lines`) | P1: Danh sách rỗng `[]`; P2: Dòng thường theo sau bởi 1 mục list (`- a`, `* a`, `+ a`, `1. a`) → chèn `""` trước mục đầu; P3: Nhiều mục list liên tiếp → chỉ chèn 1 `""` trước mục đầu; P4: Danh sách ngắt bởi dòng trống rồi có danh sách mới → reset và chèn `""` cho danh sách mới; P5: Dòng thường không phải list → giữ nguyên | không có |
| Văn bản đầu vào cho `convert` (`text`) | P1: Cú pháp gạch ngang `~~text~~` → `<del>text</del>`; P2: Danh sách không có dòng trống phía trước → sinh `<ul><li>...</li></ul>` | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (14 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-078-BB-01` | Phân hoạch | markdown_engine(): P1, P2 | Đã gọi markdown_engine.cache_clear() | e1 = markdown_engine(); e2 = markdown_engine() | e1 is e2, strikethrough có trong inlinePatterns, breakless_lists có trong preprocessors | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-02` | Phân hoạch | lines: P1 (rỗng) | Lấy preprocessor breakless_lists từ markdown_engine() | pp.run([]) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-03` | Phân hoạch | lines: P2, P3 (đoạn văn + nhiều mục list liên tiếp) | Lấy preprocessor breakless_lists | pp.run(["Intro", "- a", "- b"]) | ["Intro", "", "- a", "- b"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-04` | Phân hoạch | lines: P4 (dòng trống reset trạng thái giữa 2 danh sách) | Lấy preprocessor breakless_lists | pp.run(["- a", "   ", "1. b"]) | ["", "- a", "   ", "", "1. b"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-05` | Phân hoạch | lines: P5 (chỉ văn bản thường) | Lấy preprocessor breakless_lists | pp.run(["Hello", "World"]) | ["Hello", "World"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-06` | Phân hoạch | text: P1, P2 (strikethrough + breakless list) | engine = markdown_engine() | engine.reset().convert("~~old~~\n- item1\n- item2") | HTML chứa `<del>old</del>` và `<ul>` với `<li>item1</li>`, `<li>item2</li>` | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-07` | Biên | len(lines) = 0 (min, P1) | Preprocessor breakless_lists | pp.run([]) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-08` | Cận biên | len(lines) = 1 (min+1, 1 mục list) | Preprocessor breakless_lists | pp.run(["- a"]) | ["", "- a"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-09` | Cận biên | len(lines) = 2 (2 mục list liên tiếp) | Preprocessor breakless_lists | pp.run(["- a", "- b"]) | ["", "- a", "- b"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-10` | Biên | Thụt lề 0 khoảng trắng (^ {0,3}, min khớp) | Preprocessor breakless_lists | pp.run(["Intro", "- a"]) | ["Intro", "", "- a"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-11` | Biên | Thụt lề 3 khoảng trắng (^ {0,3}, max khớp) | Preprocessor breakless_lists | pp.run(["Intro", "   - a"]) | ["Intro", "", "   - a"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-12` | Cận biên | Thụt lề 4 khoảng trắng (max+1, không khớp LIST_INTERRUPT_RE) | Preprocessor breakless_lists | pp.run(["Intro", "    - a"]) | ["Intro", "    - a"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-13` | Cận biên | Thụt lề 1 khoảng trắng (min+1, khớp LIST_INTERRUPT_RE) | Preprocessor breakless_lists | pp.run(["Intro", " - a"]) | ["Intro", "", " - a"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-078-BB-14` | Cận biên | Thụt lề 2 khoảng trắng (max-1, khớp LIST_INTERRUPT_RE) | Preprocessor breakless_lists | pp.run(["Intro", "  - a"]) | ["Intro", "", "  - a"] | Đúng như kết quả mong đợi | **Pass** |
