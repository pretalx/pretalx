# Kiểm thử Hộp đen hợp nhất — V2-338 (`TableExportView.table_picker_form`)

- **File nguồn:** `src/pretalx/orga/views/exports.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_338_TableExportView_table_picker_form.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lựa chọn bảng xuất (self.export_table_choices) | Số lượng phần tử (bước nhảy 1) | 2 lựa chọn | 0 lựa chọn (rỗng, không thể < 0); 1 lựa chọn |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Lớp bảng xuất đã chọn (self.export_table_class).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Lớp bảng xuất đã chọn (self.export_table_class) | P1: đã chọn lớp bảng (khác None); P2: chưa chọn lớp bảng (None) | Không có |
| Danh sách lựa chọn bảng xuất (self.export_table_choices) | P1: danh sách rỗng (0 lựa chọn); P2: danh sách có ít nhất 1 lựa chọn (>= 1 lựa chọn) | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-338-BB-01` | Phân hoạch | self.export_table_class: P1 | view.export_table_class=SubmissionTable | view.table_picker_form | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-338-BB-02` | Phân hoạch | self.export_table_class: P2 | export_table_class=None; export_table_choices=[('SubmissionTable','Sessions'),('SpeakerTable','Speakers')] | view.table_picker_form | Instance TablePickerForm với choices == export_table_choices (2 mục) | Đúng như kết quả mong đợi | **Pass** |
| `V2-338-BB-03` | Biên | choices: 0 | export_table_class=None; export_table_choices=[] | view.table_picker_form | TablePickerForm với choices rỗng (không None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-338-BB-04` | Cận biên | choices: 1 | export_table_class=None; export_table_choices=[('SubmissionTable','Sessions')] | view.table_picker_form | TablePickerForm với 1 choice | Đúng như kết quả mong đợi | **Pass** |
