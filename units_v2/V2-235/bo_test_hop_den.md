# Kiểm thử Hộp đen hợp nhất — V2-235 (`check_postgres_version_deploy`)

- **File nguồn:** `src/pretalx/common/checks.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_235_check_postgres_version_deploy.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| App_configs | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | độ dài danh sách `app_configs`: 0 (`[]`, biên) vs 1 (`[cfg1]`, cận biên) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| App_configs | P1: None → gọi _postgres_version_messages(); P2: danh sách rỗng [] → gọi _postgres_version_messages(); P3: danh sách không rỗng [cfg1, ...] → trả về [] | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-235-BB-01` | Phân hoạch | app_configs: P1 (None) | _postgres_version_messages() trả về [Warning('pretalx.W007')] | check_postgres_version_deploy(None) | Trả về [Warning('pretalx.W007')] | Đúng như kết quả mong đợi | **Pass** |
| `V2-235-BB-02` | Phân hoạch | app_configs: P2 ([]) | _postgres_version_messages() trả về [Warning('pretalx.W007')] | check_postgres_version_deploy([]) | Trả về [Warning('pretalx.W007')] | Đúng như kết quả mong đợi | **Pass** |
| `V2-235-BB-03` | Phân hoạch | app_configs: P3 (không rỗng) | _postgres_version_messages() trả về [Warning('pretalx.W007')] | check_postgres_version_deploy(['app1', 'app2']) | Trả về [] và không gọi _postgres_version_messages() | Đúng như kết quả mong đợi | **Pass** |
| `V2-235-BVA-01` | Biên | len(app_configs) = 0 ([]) | _postgres_version_messages() trả về ['W007'] | check_postgres_version_deploy([]) | Trả về ['W007'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-235-BVA-02` | Cận biên | len(app_configs) = 1 ([cfg1]) | _postgres_version_messages() trả về ['W007'] | check_postgres_version_deploy(['cfg1']) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
