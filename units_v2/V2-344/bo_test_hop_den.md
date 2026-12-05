# Kiểm thử Hộp đen hợp nhất — V2-344 (`TeamView.perform_delete`)

- **File nguồn:** `src/pretalx/orga/views/organiser.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_344_TeamView_perform_delete.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Warnings (từ check_access_permissions(self.request.organiser)) | Số lượng phần tử (bước nhảy 1) | kích thước giữa miền hợp lệ | số lượng phần tử vòng lặp for: 0 (biên), 1 và 2 (cận biên) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Warnings (từ check_access_permissions(self.request.organiser)) | P1: danh sách rỗng [] → không phát cảnh báo; P2: danh sách có >= 1 cặp (__, message) → phát messages.warning cho từng phần tử | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-344-BB-01` | Phân hoạch | warnings: P1 ([]) | self.object có log_action, invites.all().delete(), delete(); check_access_permissions trả về [] | view.perform_delete() | Ghi log "pretalx.team.delete", xóa invites, xóa team, gọi messages.success "The team was removed.", không gọi messages.warning, trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-344-BB-02` | Phân hoạch | warnings: P2 (2 cảnh báo) | check_access_permissions trả về [("c1", "Warn 1"), ("c2", "Warn 2")] | view.perform_delete() | Thực hiện đủ thao tác xóa + messages.success, gọi messages.warning lần lượt với "Warn 1" và "Warn 2", trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-344-BB-03` | Biên | len(warnings) = 0 (vòng lặp 0 lần) | check_access_permissions trả về [] | view.perform_delete() | Không gọi messages.warning; gọi messages.success; trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-344-BB-04` | Cận biên | len(warnings) = 1 (vòng lặp 1 lần) | check_access_permissions trả về [("k1", "Only warning")] | view.perform_delete() | Gọi messages.warning đúng 1 lần với "Only warning"; trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-344-BB-05` | Cận biên | len(warnings) = 2 (vòng lặp 2 lần) | check_access_permissions trả về [("k1", "W1"), ("k2", "W2")] | view.perform_delete() | Gọi messages.warning đúng 2 lần với "W1", "W2"; trả về True | Đúng như kết quả mong đợi | **Pass** |
