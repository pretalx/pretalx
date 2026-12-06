# Kiểm thử Hộp đen hợp nhất — V2-246 (`settings_keys`)

- **File nguồn:** `src/pretalx/common/log.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_246_settings_keys.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng biểu mẫu (forms) | Số lượng phần tử (bước nhảy 1) | 1 biểu mẫu | 0 biểu mẫu (min, không thể < 0), 1 biểu mẫu (biên >= 1), 2 biểu mẫu (cận biên trên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Thuộc tính Meta của biểu mẫu (form.Meta), Danh sách trường JSON (form.Meta.json_fields), Danh sách trường cài đặt (form.Meta.hierarkey_fields).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số lượng biểu mẫu (forms) | P1: 0 biểu mẫu → trả về []; P2: từ 1 biểu mẫu trở lên → gom khóa theo thứ tự | không có |
| Danh sách trường JSON (form.Meta.json_fields) | P1: không khai báo → bỏ qua; P2: từ điển {tên: đường_dẫn} → thêm 'đường_dẫn.tên' | không có |
| Danh sách trường cài đặt (form.Meta.hierarkey_fields) | P1: không khai báo → bỏ qua; P2: bộ tên trường → thêm 'settings.tên' | không có |
| Thuộc tính Meta của biểu mẫu (form.Meta) | P1: có lớp Meta | P2: lớp biểu mẫu không có Meta → ném AttributeError |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-246-BB-01` | Phân hoạch | số biểu mẫu: P2; json_fields: P2; hierarkey_fields: P2; Meta: P1 | FormA.Meta.json_fields={'a':'p'}, FormA.Meta.hierarkey_fields=('b',) | settings_keys(FormA) | Trả về ['p.a','settings.b'] (json trước hierarkey) | Đúng như kết quả mong đợi | **Pass** |
| `V2-246-BB-02` | Phân hoạch | số biểu mẫu: P2; json_fields: P1; hierarkey_fields: P1; Meta: P1 | FormA.Meta không khai báo json_fields/hierarkey_fields | settings_keys(FormA) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-246-BB-03` | Phân hoạch | Meta: P2 | class không có Meta | settings_keys(object) | Ném AttributeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-246-BB-04` | Biên | số biểu mẫu: P1 (0 biểu mẫu, min, không thể < 0) | - | settings_keys() | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-246-BB-05` | Biên | số biểu mẫu: P2 (1 biểu mẫu, biên >= 1) | FormA.Meta.json_fields={'heading_font':'display_settings'} | settings_keys(FormA) | Trả về ['display_settings.heading_font'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-246-BB-06` | Cận biên | số biểu mẫu: P2 (2 biểu mẫu, cận biên trên) | FormA json {'a':'p'} + hierarkey ('b',); FormB hierarkey ('c',) | settings_keys(FormA, FormB) | Trả về ['p.a','settings.b','settings.c'] (json trước hierarkey, theo thứ tự form) | Đúng như kết quả mong đợi | **Pass** |
