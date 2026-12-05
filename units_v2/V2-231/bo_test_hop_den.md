# Kiểm thử Hộp đen hợp nhất — V2-231 (`SubmissionsEditView.signup_capacity`)

- **File nguồn:** `src/pretalx/cfp/views/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_231_SubmissionsEditView_signup_capacity.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.signup_enabled | P1: False → trả về None; P2: True → trả về self.object.effective_signup_capacity | không có |
| Self.object.effective_signup_capacity | P1: số nguyên dương (vd. 50); P2: None (không giới hạn chỗ) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-231-BB-01` | Phân hoạch | self.signup_enabled: P1 | view.signup_enabled = False; view.object.effective_signup_capacity = 50 | view.signup_capacity | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-231-BB-02` | Phân hoạch | self.signup_enabled: P2; effective_signup_capacity: P1 | view.signup_enabled = True; view.object.effective_signup_capacity = 50 | view.signup_capacity | Trả về 50 | Đúng như kết quả mong đợi | **Pass** |
| `V2-231-BB-03` | Phân hoạch | self.signup_enabled: P2; effective_signup_capacity: P2 | view.signup_enabled = True; view.object.effective_signup_capacity = None | view.signup_capacity | Trả về None | Đúng như kết quả mong đợi | **Pass** |
