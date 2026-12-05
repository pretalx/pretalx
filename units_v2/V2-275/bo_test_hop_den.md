# Kiểm thử Hộp đen hợp nhất — V2-275 (`CRUDView.get_reverse_kwargs`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_275_CRUDView_get_reverse_kwargs.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Instance | P1: đối tượng truthy có thuộc tính self.lookup_field; P2: None (mặc định) hoặc giá trị falsy | P3: đối tượng truthy thiếu thuộc tính self.lookup_field → AttributeError |
| Self.lookup_field | P1: tên trường hợp lệ dạng str (ví dụ "pk", "slug") | không có |
| Action | P1: chuỗi tên hành động bất kỳ (ví dụ "update", "list") | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-275-BB-01` | Phân hoạch | instance: P1; lookup_field: P1 ("pk"); action: P1 | self.lookup_field = "pk", instance = SimpleNamespace(pk=42) | CRUDView.get_reverse_kwargs(self_gia, "update", instance) | Trả về {"pk": 42} | Đúng như kết quả mong đợi | **Pass** |
| `V2-275-BB-02` | Phân hoạch | instance: P1; lookup_field: P1 ("slug"); action: P1 | self.lookup_field = "slug", instance = SimpleNamespace(slug="room-a") | CRUDView.get_reverse_kwargs(self_gia, "delete", instance) | Trả về {"slug": "room-a"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-275-BB-03` | Phân hoạch | instance: P2 (None); lookup_field: P1; action: P1 | self.lookup_field = "pk" | CRUDView.get_reverse_kwargs(self_gia, "list") | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-275-BB-04` | Phân hoạch | instance: P3; lookup_field: P1; action: P1 | self.lookup_field = "slug", instance = SimpleNamespace(pk=1) | CRUDView.get_reverse_kwargs(self_gia, "update", instance) | Ném AttributeError | Đúng như kết quả mong đợi | **Pass** |
