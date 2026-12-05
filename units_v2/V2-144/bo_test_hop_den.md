# Bộ kiểm thử Hộp đen hợp nhất — V2-144 (`PretalxExceptionReporter.user`)

- **File nguồn:** `src/pretalx/common/exceptions.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_144_PretalxExceptionReporter_user.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.request / self.request.user`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.request / self.request.user` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: request=None hoặc không có thuộc tính user hoặc user=None → ""; P2: user ẩn danh (is_anonymous=True) → "an anonymous user"; P3: user đã đăng nhập (is_anonymous=False, có name, email) → "{name} <{email}>" | — | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-144-BB-01` | Phân hoạch | self.request: P1 (request=None) | reporter.request = None | reporter.user | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-144-BB-02` | Phân hoạch | self.request: P1 (request không có thuộc tính user) | reporter.request = SimpleNamespace() | reporter.user | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-144-BB-03` | Phân hoạch | self.request: P1 (request.user=None) | reporter.request = SimpleNamespace(user=None) | reporter.user | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-144-BB-04` | Phân hoạch | self.request: P2 (is_anonymous=True) | reporter.request = SimpleNamespace(user=SimpleNamespace(is_anonymous=True)) | reporter.user | "an anonymous user" | Đúng như kết quả mong đợi | **Pass** |
| `V2-144-BB-05` | Phân hoạch | self.request: P3 (is_anonymous=False) | reporter.request = SimpleNamespace(user=SimpleNamespace(is_anonymous=False, name="Alice", email="alice@example.com")) | reporter.user | "Alice <alice@example.com>" | Đúng như kết quả mong đợi | **Pass** |
