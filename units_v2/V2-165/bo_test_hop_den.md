# Kiểm thử Hộp đen hợp nhất — V2-165 (`OrgaCRUDView.get_reverse_kwargs`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_165_OrgaCRUDView_get_reverse_kwargs.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.event | P1: có đối tượng event (khác None, có .slug) → thêm result['event'] = self.event.slug; P2: None → kiểm tra self.organiser | không có |
| Self.organiser | P1: có đối tượng organiser (khác None, có .slug) → thêm result['organiser'] = self.organiser.slug khi self.event là None; P2: None → không thêm khóa | không có |
| *args, **tham số bổ sung | P1: không truyền tham số phụ; P2: có tham số phụ truyền tiếp cho super().get_reverse_kwargs | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-165-BB-01` | Phân hoạch | self.event: P1; self.organiser: P2; *args, **kwargs: P1 | super().get_reverse_kwargs() trả về {'pk': 1} | self.event = SimpleNamespace(slug='conf2026'), self.organiser = None, get_reverse_kwargs() | {'pk': 1, 'event': 'conf2026'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-165-BB-02` | Phân hoạch | self.event: P1; self.organiser: P1; *args, **kwargs: P2 | super().get_reverse_kwargs(*args, **kwargs) trả về {'pk': 2} | self.event = SimpleNamespace(slug='conf2026'), self.organiser = SimpleNamespace(slug='org1'), get_reverse_kwargs('a', extra=1) | {'pk': 2, 'event': 'conf2026'} (không có 'organiser', chuyển tiếp ('a',) và {'extra': 1} cho super()) | Đúng như kết quả mong đợi | **Pass** |
| `V2-165-BB-03` | Phân hoạch | self.event: P2; self.organiser: P1; *args, **kwargs: P1 | super().get_reverse_kwargs() trả về {'pk': 3} | self.event = None, self.organiser = SimpleNamespace(slug='org1'), get_reverse_kwargs() | {'pk': 3, 'organiser': 'org1'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-165-BB-04` | Phân hoạch | self.event: P2; self.organiser: P2; *args, **kwargs: P1 | super().get_reverse_kwargs() trả về {'pk': 4} | self.event = None, self.organiser = None, get_reverse_kwargs() | {'pk': 4} (không có 'event' hay 'organiser') | Đúng như kết quả mong đợi | **Pass** |
