# Kiểm thử Hộp đen hợp nhất — V2-197 (`CfP.copy_data_from`)

- **File nguồn:** `src/pretalx/submission/models/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_197_CfP_copy_data_from.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số thuộc tính bỏ qua (skip_attributes) | Số lượng phần tử (bước nhảy 1) | 3 thuộc tính | 0 (không thể < 0), 1, 5, 6 (tối đa 6 thuộc tính có thể sao chép) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Đối tượng CfP nguồn (other_cfp).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Đối tượng CfP nguồn (other_cfp) | P1: Có đủ 6 thuộc tính (headline, text, opening, deadline, settings, fields) | P2: Thiếu ít nhất 1 thuộc tính cần sao chép (ném AttributeError) |
| Danh sách thuộc tính bỏ qua (skip_attributes) | P1: None hoặc rỗng (sao chép đủ 6 thuộc tính); P2: Chứa một phần trong 6 thuộc tính (bỏ qua các thuộc tính đó); P3: Chứa đủ cả 6 thuộc tính (không sao chép thuộc tính nào); P4: Chứa tên ngoài danh sách 6 thuộc tính (vẫn sao chép đủ 6 thuộc tính) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-197-BB-01` | Phân hoạch | other_cfp: P1; skip_attributes: P1 (None) | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=None) | Cả 6 thuộc tính của self bằng other_cfp, self.save() được gọi 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-02` | Phân hoạch | other_cfp: P1; skip_attributes: P2 | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=['deadline', 'settings']) | deadline và settings giữ nguyên; 4 thuộc tính còn lại bằng other_cfp; gọi self.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-03` | Phân hoạch | other_cfp: P1; skip_attributes: P3 | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=['headline','text','opening','deadline','settings','fields']) | Cả 6 thuộc tính của self giữ nguyên; vẫn gọi self.save() 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-04` | Phân hoạch | other_cfp: P1; skip_attributes: P4 | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=['nonexistent']) | Cả 6 thuộc tính của self bằng other_cfp; gọi self.save() 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-05` | Phân hoạch | other_cfp: P2; skip_attributes: P1 | other_cfp thiếu thuộc tính fields | CfP.copy_data_from(self, other_cfp) | Ném AttributeError, không gọi self.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-06` | Biên | len(skip_attributes) = 0 (min) | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=[]) | Sao chép đủ 6 thuộc tính, gọi self.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-07` | Cận biên | len(skip_attributes) = 1 (min+1) | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=['headline']) | Giữ nguyên headline, sao chép 5 thuộc tính còn lại, gọi self.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-08` | Cận biên | len(skip_attributes) = 5 (max-1) | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=['headline','text','opening','deadline','settings']) | Chỉ sao chép fields, 5 thuộc tính còn lại giữ nguyên, gọi self.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-09` | Biên | len(skip_attributes) = 6 (max) | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=['headline','text','opening','deadline','settings','fields']) | Không sao chép thuộc tính nào, vẫn gọi self.save() | Đúng như kết quả mong đợi | **Pass** |
