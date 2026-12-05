# Kiểm thử Hộp đen hợp nhất — V2-144 (`PretalxExceptionReporter.user`)

- **File nguồn:** `src/pretalx/common/exceptions.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_144_PretalxExceptionReporter_user.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request / self.request.user | P1: request=None hoặc không có thuộc tính user hoặc user=None → ""; P2: user ẩn danh (is_anonymous=True) → "an anonymous user"; P3: user đã đăng nhập (is_anonymous=False, có name, email) → "{name} <{email}>" | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-144-BB-01` | Phân hoạch | self.request: P1 (request=None) | reporter.request = None | reporter.user | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-144-BB-02` | Phân hoạch | self.request: P1 (request không có thuộc tính user) | reporter.request = SimpleNamespace() | reporter.user | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-144-BB-03` | Phân hoạch | self.request: P1 (request.user=None) | reporter.request = SimpleNamespace(user=None) | reporter.user | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-144-BB-04` | Phân hoạch | self.request: P2 (is_anonymous=True) | reporter.request = SimpleNamespace(user=SimpleNamespace(is_anonymous=True)) | reporter.user | "an anonymous user" | Đúng như kết quả mong đợi | **Pass** |
| `V2-144-BB-05` | Phân hoạch | self.request: P3 (is_anonymous=False) | reporter.request = SimpleNamespace(user=SimpleNamespace(is_anonymous=False, name="Alice", email="alice@example.com")) | reporter.user | "Alice <alice@example.com>" | Đúng như kết quả mong đợi | **Pass** |
