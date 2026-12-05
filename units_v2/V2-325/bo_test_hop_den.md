# Kiểm thử Hộp đen hợp nhất — V2-325 (`ResetView.get_success_url`)

- **File nguồn:** `src/pretalx/orga/views/auth.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_325_ResetView_get_success_url.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.event | P1: có đối tượng event truthy với .slug → URL đăng nhập của sự kiện (orga:event.login); P2: self.request.event = None → URL đăng nhập chung (orga:login); P3: self.request không có thuộc tính event → URL đăng nhập chung (orga:login) | không có phân hoạch không hợp lệ |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-325-BB-01` | Phân hoạch | self.request.event: P1 | self.request = SimpleNamespace(event=SimpleNamespace(slug='democon')) | ResetView.get_success_url(self_gia) | Trả về reverse('orga:event.login', kwargs={'event': 'democon'}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-325-BB-02` | Phân hoạch | self.request.event: P2 | self.request = SimpleNamespace(event=None) | ResetView.get_success_url(self_gia) | Trả về reverse('orga:login') | Đúng như kết quả mong đợi | **Pass** |
| `V2-325-BB-03` | Phân hoạch | self.request.event: P3 | self.request = SimpleNamespace() (không có thuộc tính event) | ResetView.get_success_url(self_gia) | Trả về reverse('orga:login') | Đúng như kết quả mong đợi | **Pass** |
