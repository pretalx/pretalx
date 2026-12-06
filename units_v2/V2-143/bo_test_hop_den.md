# Kiểm thử Hộp đen hợp nhất — V2-143 (`check_admin_email`)

- **File nguồn:** `src/pretalx/common/checks.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_143_check_admin_email.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách quản trị viên (settings.ADMINS) | Số lượng phần tử (bước nhảy 1) | 3 địa chỉ | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Danh sách ứng dụng kiểm tra (app_configs).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách ứng dụng kiểm tra (app_configs) | P1: None hoặc [] (falsy) → kiểm tra cấu hình | P2: danh sách app config khác rỗng → bỏ qua, trả [] |
| Danh sách quản trị viên (settings.ADMINS) | P1: rỗng (0 phần tử → cảnh báo I002); P2: có từ 1 phần tử trở lên → [] | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-143-BB-01` | Phân hoạch | app_configs: P2 | settings.ADMINS=[] | app_configs=[<AppConfig common>] | Trả về [] (không kiểm tra ADMINS) | Đúng như kết quả mong đợi | **Pass** |
| `V2-143-BB-02` | Biên | app_configs: P1; settings.ADMINS (số phần tử): P1 / min (0) | settings.ADMINS=[] | app_configs=None | Trả về list 1 CheckMessage level=INFO, id='pretalx.I002' | Đúng như kết quả mong đợi | **Pass** |
| `V2-143-BB-03` | Cận biên | app_configs: P1; settings.ADMINS (số phần tử): P2 / min+1 (1) | settings.ADMINS=[('Admin','admin@example.org')] | app_configs=None | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-143-BB-04` | Cận biên | settings.ADMINS (số phần tử): P2 / min+2 (2) | settings.ADMINS có 2 phần tử | app_configs=[] | Trả về [] (app_configs=[] falsy vẫn kiểm tra) | Đúng như kết quả mong đợi | **Pass** |
