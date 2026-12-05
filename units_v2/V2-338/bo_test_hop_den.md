# Bộ kiểm thử Hộp đen hợp nhất — V2-338 (`TableExportView.table_picker_form`)

- **File nguồn:** `src/pretalx/orga/views/exports.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_338_TableExportView_table_picker_form.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `choices` — Kiểu/bước: `int / miền có thứ tự (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: choices: 0.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.export_table_class`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.export_table_class` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có class -> None; P2: None -> TablePickerForm | - | Không có biên số – chỉ phân hoạch |
| `choices` | int / miền có thứ tự (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | choices: 0 |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U374-BB-01` | Phân hoạch | self.export_table_class: P1 | view.export_table_class=SubmissionTable | view.table_picker_form | None | Đúng như kết quả mong đợi | **Pass** |
| `U374-BB-02` | Phân hoạch | self.export_table_class: P2 | export_table_class=None; export_table_choices=[('SubmissionTable','Sessions'),('SpeakerTable','Speakers')] | view.table_picker_form | Instance TablePickerForm với choices == export_table_choices (2 mục) | Đúng như kết quả mong đợi | **Pass** |
| `U374-BB-03` | Biên | choices: 0 | export_table_class=None; export_table_choices=[] | view.table_picker_form | TablePickerForm với choices rỗng (không None) | Đúng như kết quả mong đợi | **Pass** |
| `U374-BB-04` | Cận biên | choices: 1 | export_table_class=None; export_table_choices=[('SubmissionTable','Sessions')] | view.table_picker_form | TablePickerForm với 1 choice | Đúng như kết quả mong đợi | **Pass** |
