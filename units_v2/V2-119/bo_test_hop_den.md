# Bộ kiểm thử Hộp đen hợp nhất — V2-119 (`FontSelect.create_option`)

- **File nguồn:** `src/pretalx/orga/forms/widgets.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_119_FontSelect_create_option.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `value`, `self.fonts[value] (khi value thuộc self.fonts)`, `self.default_font`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `value` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: chuỗi khác rỗng thuộc self.fonts; P2: chuỗi khác rỗng không thuộc self.fonts; P3: rỗng '' hoặc None | — | không có biên số – chỉ phân hoạch |
| `self.fonts[value] (khi value thuộc self.fonts)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có 'sample' khác rỗng → gán data-font-family và data-font-sample; P2: không có 'sample' hoặc 'sample' == '' → chỉ gán data-font-family | — | không có biên số – chỉ phân hoạch |
| `self.default_font` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: khác rỗng (áp dụng khi not value); P2: None hoặc '' | — | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-119-BB-01` | Phân hoạch | value: P1; self.fonts[value]: P1 | fonts={'Inter': {'sample': 'AaBb'}} | create_option('font', 'Inter', 'Inter', False, 0) | attrs['data-font-family'] == 'Inter' và attrs['data-font-sample'] == 'AaBb' | Đúng như kết quả mong đợi | **Pass** |
| `V2-119-BB-02` | Phân hoạch | value: P1; self.fonts[value]: P2 | fonts={'Roboto': {'sample': ''}} | create_option('font', 'Roboto', 'Roboto', False, 1) | attrs['data-font-family'] == 'Roboto', không có 'data-font-sample' | Đúng như kết quả mong đợi | **Pass** |
| `V2-119-BB-03` | Phân hoạch | value: P2; self.default_font: P1 | fonts={'Inter': {}}, default_font='Titillium' | create_option('font', 'Unknown', 'Unknown', False, 2) | Không thêm data-font-family và data-font-sample | Đúng như kết quả mong đợi | **Pass** |
| `V2-119-BB-04` | Phân hoạch | value: P3; self.default_font: P1 | fonts={}, default_font='Titillium' | create_option('font', '', 'Default', True, 0) | attrs['data-font-family'] == 'Titillium', không có 'data-font-sample' | Đúng như kết quả mong đợi | **Pass** |
| `V2-119-BB-05` | Phân hoạch | value: P3; self.default_font: P2 | fonts={}, default_font=None | create_option('font', '', 'Default', False, 0) | Không thêm data-font-family và data-font-sample | Đúng như kết quả mong đợi | **Pass** |
