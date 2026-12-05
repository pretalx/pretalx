# Kiểm thử Hộp đen hợp nhất — V2-075 (`GenerateCode.save`)

- **File nguồn:** `src/pretalx/common/models/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_075_GenerateCode_save.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Tham số bổ sung["update_fields"] | date (YYYY-MM-DD) (ε = 1 ngày) | mức bình thường giữa vùng hợp lệ | độ dài `update_fields`: 0 (`[]`), 1 (`["name"]`) |
| Số lần IntegrityError liên tiếp khi super().save() | Số lượng phần tử (bước nhảy 1) | kích thước giữa miền hợp lệ | 0, 1, 2 (biên thành công tối đa), 3 (cận biên vượt ngưỡng) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Getattr(self, self.code_property, None).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Getattr(self, self.code_property, None) | P1: đã có mã (truthy, vd "EXIST1") → lưu trực tiếp; P2: chưa có mã (None hoặc "") → sinh mã với retry | không có |
| Tham số bổ sung["update_fields"] | P1: không truyền "update_fields"; P2: truyền "update_fields" (vd ["name"]) → hợp nhất thêm self.code_property | không có |
| Số lần IntegrityError liên tiếp khi super().save() | P1: 0 lần (thành công ngay lần 1); P2: 1–2 lần (reset mã thành None và thử lại thành công) | P3: >= 3 lần (lần 3 attempt == 2 vẫn lỗi → ném lại IntegrityError) |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-075-BB-01` | Phân hoạch | code: P1; update_fields: P1; IntegrityError: P1 | Đối tượng GenerateCode có code="EXIST1", code_property="code" | obj.save(force_insert=True) | Gọi thẳng super().save(force_insert=True), không gọi assign_code(), giữ nguyên code="EXIST1" | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-02` | Phân hoạch | code: P2; update_fields: P1; IntegrityError: P1 | Đối tượng có code=None, super().save() thành công lần đầu | obj.save() | Gọi assign_code() 1 lần, gọi super().save() trong transaction.atomic() và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-03` | Phân hoạch | code: P2; update_fields: P2; IntegrityError: P1 | Đối tượng có code=None, super().save() thành công lần đầu | obj.save(update_fields=["title"]) | kwargs["update_fields"] trở thành {"code", "title"}, gọi assign_code() 1 lần và lưu thành công | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-04` | Phân hoạch | code: P2; update_fields: P1; IntegrityError: P2 | Đối tượng có code=None, super().save() ném IntegrityError 1 lần rồi thành công | obj.save() | Lần 1 reset code=None, lần 2 gọi assign_code() lại và trả về kết quả thành công | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-05` | Phân hoạch | code: P2; update_fields: P1; IntegrityError: P3 | Đối tượng có code=None, super().save() ném IntegrityError cả 3 lần | obj.save() | Gọi assign_code() 3 lần và ném lại IntegrityError ở lần thử thứ 3 | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-06` | Biên | Số lần IntegrityError = 0 (min, P1) | code=None, super().save() thành công ngay lần 1 | obj.save() | Thành công ở lần thử đầu tiên (assign_code gọi 1 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-07` | Cận biên | Số lần IntegrityError = 1 (min+1, P2) | code=None, super().save() lỗi 1 lần rồi thành công | obj.save() | Thành công ở lần thử thứ 2 (assign_code gọi 2 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-08` | Biên | Số lần IntegrityError = 2 (max thành công, P2) | code=None, super().save() lỗi 2 lần rồi thành công ở lần 3 (attempt == 2) | obj.save() | Thành công ở lần thử thứ 3 (assign_code gọi 3 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-09` | Cận biên | Số lần IntegrityError = 3 (max+1, P3) | code=None, super().save() lỗi cả 3 lần | obj.save() | Ném IntegrityError ở lần thử thứ 3 (assign_code gọi 3 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-10` | Biên | len(update_fields) = 0 (min, P2) | code=None, super().save() thành công | obj.save(update_fields=[]) | kwargs["update_fields"] == {"code"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-11` | Cận biên | len(update_fields) = 1 (min+1, P2) | code=None, super().save() thành công | obj.save(update_fields=["name"]) | kwargs["update_fields"] == {"code", "name"} | Đúng như kết quả mong đợi | **Pass** |
