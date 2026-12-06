# Kiểm thử Hộp đen hợp nhất — V2-161 (`PretalxTable.configuration_form`)

- **File nguồn:** `src/pretalx/common/tables/table.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_161_PretalxTable_configuration_form.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số cột khả dụng (self.available_columns) | Số lượng phần tử (bước nhảy 1) | 2 cột | 0 (rỗng, không thể < 0), 1 (1 cột khả dụng) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Cho phép cấu hình (`self.configurable`), Danh sách cột mặc định (`self.default_columns`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Cho phép cấu hình (self.configurable) | P1: False → trả về None; P2: True → tiếp tục kiểm tra cột | Không có |
| Danh sách cột mặc định (self.default_columns) | P1: rỗng hoặc None; P2: có ít nhất 1 cột (vd ['title']) | Không có |
| Danh sách cột khả dụng (self.available_columns) | P1: rỗng (0 cột); P2: có ít nhất 1 cột (> 0 cột) | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-161-BB-01` | Phân hoạch | configurable: P1 (False) | configurable=False, default_columns=['title'], available_columns=['col1'] | PretalxTable.configuration_form.func(self) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-161-BB-02` | Phân hoạch | configurable: P2; default_columns: P1; available_columns: P1 | configurable=True, default_columns=[], available_columns=[] | PretalxTable.configuration_form.func(self) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-161-BB-03` | Phân hoạch | configurable: P2; default_columns: P2; available_columns: P1 | configurable=True, default_columns=['title'], available_columns=[] | PretalxTable.configuration_form.func(self) | Trả về TablePreferencesForm(table=self) | Đúng như kết quả mong đợi | **Pass** |
| `V2-161-BB-04` | Phân hoạch | configurable: P2; default_columns: P1; available_columns: P2 | configurable=True, default_columns=[], available_columns=['extra'] | PretalxTable.configuration_form.func(self) | Trả về TablePreferencesForm(table=self) | Đúng như kết quả mong đợi | **Pass** |
| `V2-161-BB-05` | Phân hoạch | configurable: P2; default_columns: P2; available_columns: P2 | configurable=True, default_columns=['title'], available_columns=['extra'] | PretalxTable.configuration_form.func(self) | Trả về TablePreferencesForm(table=self) | Đúng như kết quả mong đợi | **Pass** |
| `V2-161-BB-06` | Biên | len(available_columns) = 0 (ngưỡng > 0 sai) | configurable=True, default_columns=[], available_columns=[] | PretalxTable.configuration_form.func(self) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-161-BB-07` | Cận biên | len(available_columns) = 1 (0 + 1, ngưỡng > 0 đúng) | configurable=True, default_columns=[], available_columns=['col1'] | PretalxTable.configuration_form.func(self) | Trả về TablePreferencesForm(table=self) | Đúng như kết quả mong đợi | **Pass** |
