# Bộ kiểm thử Hộp đen hợp nhất — V2-118 (`LanguageWidgetMixin.optgroups`)

- **File nguồn:** `src/pretalx/orga/forms/widgets.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_118_LanguageWidgetMixin_optgroups.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.choices` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử `self.choices`: 0, 1, 2.
  - `value` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử `value`: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `attrs`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.choices` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng []; P2: chỉ gồm ngôn ngữ official=True; P3: chỉ gồm ngôn ngữ official=False/không có khóa 'official'; P4: gồm cả official=True và official=False | P5: chứa mã ngôn ngữ không có trong settings.LANGUAGES_INFORMATION → KeyError | số phần tử `self.choices`: 0, 1, 2 |
| `value` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: chứa str(option_value) → selected=True; P2: không chứa str(option_value) (hoặc rỗng) → selected=False | — | số phần tử `value`: 0, 1, 2 |
| `attrs` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None; P2: dict thuộc tính HTML truyền vào create_option | — | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-118-BB-01` | Phân hoạch | self.choices: P1; value: P2; attrs: P1 | LANGUAGES_INFORMATION có en, vi | optgroups(self, 'locale', []) với choices=[] | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-02` | Phân hoạch | self.choices: P2; value: P1; attrs: P1 | en là official=True | optgroups(self, 'locale', ['en']) với choices=[('en', 'English')] | 1 nhóm official tại index 0, option 'en' có selected=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-03` | Phân hoạch | self.choices: P3; value: P2; attrs: P1 | vi là official=False | optgroups(self, 'locale', []) với choices=[('vi', 'Vietnamese')] | 1 nhóm community tại index 0, option 'vi' có selected=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-04` | Phân hoạch | self.choices: P4; value: P1+P2; attrs: P2 | en official, vi community | optgroups(self, 'locale', ['vi'], attrs={'class': 'lang'}) với choices=[('en', 'English'), ('vi', 'Vietnamese')] | 2 nhóm: official (index 0, selected=False) và community (index 1, selected=True), truyền attrs={'class': 'lang'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-05` | Phân hoạch | self.choices: P5; value: P2; attrs: P1 | 'xx' không có trong LANGUAGES_INFORMATION | optgroups(self, 'locale', []) với choices=[('xx', 'Unknown')] | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-06` | Biên | số phần tử self.choices: 0 (min) | LANGUAGES_INFORMATION hợp lệ | choices=[], value=[] | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-07` | Cận biên | số phần tử self.choices: 1 (min+1) | en official | choices=[('en', 'English')], value=[] | 1 nhóm chứa 1 option tại index=0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-08` | Cận biên | số phần tử self.choices: 2 (vòng lặp 2 lần) | en, de đều official | choices=[('en', 'English'), ('de', 'German')], value=['en', 'de'] | 1 nhóm official chứa 2 option (index=0, 1), cả hai selected=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-09` | Biên | số phần tử value: 0 (min) | en, vi hợp lệ | choices=[('en', 'English'), ('vi', 'Vietnamese')], value=[] | Không có option nào selected=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-118-BB-10` | Cận biên | số phần tử value: 1 (min+1) | en, vi hợp lệ | choices=[('en', 'English'), ('vi', 'Vietnamese')], value=['en'] | Chỉ option 'en' có selected=True, 'vi' có selected=False | Đúng như kết quả mong đợi | **Pass** |
