# Bộ kiểm thử Hộp đen hợp nhất — V2-072 (`parse_attributes`)

- **File nguồn:** `src/pretalx/common/components.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_072_parse_attributes.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `token.split_contents() (số bit thuộc tính)` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0, 1, 2 thuộc tính.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `dạng của mỗi bit`, `name so với props`, `slots`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `token.split_contents() (số bit thuộc tính)` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: 0 thuộc tính → {}; P2: >=1 cặp name=value hợp lệ | - | 0, 1, 2 thuộc tính |
| `dạng của mỗi bit` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: 'name=value' (value có thể chứa '=') | P2: không có '='; P3: 'name=' value rỗng | Không có biên số – chỉ phân hoạch |
| `name so với props` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: name ∈ props | P2: name ∉ props (props rỗng → 'none'); P3: name trùng lặp | Không có biên số – chỉ phân hoạch |
| `slots` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: () → không in Slots; P2: có slot → in ' Slots: ...' | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U131-BB-01` | Phân hoạch | token.split_contents() (số bit thuộc tính): P2; dạng của mỗi bit: P1; name so với props: P1; slots: P2 | parser mock compile_filter; props={'href'}, slots=('body',) | token "{% link href='a=b' %}" | Trả về {'href': parser.compile_filter("'a=b'")} (tách ở dấu '=' đầu tiên) | Đúng như kết quả mong đợi | **Pass** |
| `U131-BB-02` | Phân hoạch | dạng của mỗi bit: P2 | props={'label'} | token '{% button label %}' | TemplateSyntaxError: "{% button %} takes attribute=value pairs, but got 'label'." | Đúng như kết quả mong đợi | **Pass** |
| `U131-BB-03` | Phân hoạch | dạng của mỗi bit: P3 | props={'label'} | token '{% button label= %}' | TemplateSyntaxError: "{% button %} takes attribute=value pairs, but got 'label='." | Đúng như kết quả mong đợi | **Pass** |
| `U131-BB-04` | Phân hoạch | name so với props: P2; slots: P1 | props={'label','color'}, slots=() | token "{% button size='sm' %}" | TemplateSyntaxError: "{% button %} got an unknown attribute 'size'. Accepted attributes: color, label." | Đúng như kết quả mong đợi | **Pass** |
| `U131-BB-05` | Phân hoạch | name so với props: P2 (props rỗng); slots: P2 | props=set(), slots=('footer','body') | token "{% card x='1' %}" | TemplateSyntaxError: "{% card %} got an unknown attribute 'x'. Accepted attributes: none. Slots: body, footer." | Đúng như kết quả mong đợi | **Pass** |
| `U131-BB-06` | Phân hoạch | name so với props: P3 | props={'label'} | token "{% button label='a' label='b' %}" | TemplateSyntaxError: "{% button %} got the attribute 'label' twice." | Đúng như kết quả mong đợi | **Pass** |
| `U131-BB-07` | Biên | token.split_contents() (số bit thuộc tính): P1 / số thuộc tính: 0; slots: P1 | parser mock compile_filter; props={'label','color'}, slots=() | token '{% button %}' | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `U131-BB-08` | Cận biên | token.split_contents() (số bit thuộc tính): P2 / số thuộc tính: 1 | như trên | token "{% button label='Save' %}" | Trả về {'label': parser.compile_filter("'Save'")}; compile_filter gọi 1 lần với "'Save'" | Đúng như kết quả mong đợi | **Pass** |
| `U131-BB-09` | Cận biên | token.split_contents() (số bit thuộc tính): P2 / số thuộc tính: 2 | như trên | token "{% button label='Save' color='danger' %}" | Trả về dict 2 khóa 'label','color' | Đúng như kết quả mong đợi | **Pass** |
