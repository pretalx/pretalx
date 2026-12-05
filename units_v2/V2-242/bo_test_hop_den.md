# Kiểm thử Hộp đen hợp nhất — V2-242 (`ReadOnlyFlag.clean`)

- **File nguồn:** `src/pretalx/common/forms/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_242_ReadOnlyFlag_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.read_only | P1: False → gọi và trả về super().clean(); P2: True → ném forms.ValidationError('You are trying to change read-only data.') | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-242-BB-01` | Phân hoạch | self.read_only: P2 (True) | form.read_only = True | form.clean() | Ném forms.ValidationError với nội dung 'You are trying to change read-only data.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-242-BB-02` | Phân hoạch | self.read_only: P1 (False) | form.read_only = False; super().clean() trả về {'name': 'ok'} | form.clean() | Trả về {'name': 'ok'} | Đúng như kết quả mong đợi | **Pass** |
