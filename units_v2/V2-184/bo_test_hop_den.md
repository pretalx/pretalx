# Kiểm thử Hộp đen hợp nhất — V2-184 (`filter_by_accepted_role`)

- **File nguồn:** `src/pretalx/person/domain/queries/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_184_filter_by_accepted_role.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-184-BB-01` | Phân hoạch yếu | role: P1 ("speaker") | qs là stub QuerySet | filter_by_accepted_role(qs, "speaker") | Trả về kết quả của qs.filter(accepted_submission_count__gt=0) | Đúng như kết quả mong đợi | **Pass** |
| `V2-184-BB-02` | Phân hoạch yếu | role: P2 ("submitter") | qs là stub QuerySet | filter_by_accepted_role(qs, "submitter") | Trả về kết quả của qs.filter(accepted_submission_count=0) | Đúng như kết quả mong đợi | **Pass** |
| `V2-184-BB-03` | Phân hoạch yếu | role: P3 ("") | qs là stub QuerySet | filter_by_accepted_role(qs, "") | Trả về chính qs, không gọi qs.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-184-BB-04` | Phân hoạch yếu | role: P3 (None) | qs là stub QuerySet | filter_by_accepted_role(qs, None) | Trả về chính qs, không gọi qs.filter | Đúng như kết quả mong đợi | **Pass** |
