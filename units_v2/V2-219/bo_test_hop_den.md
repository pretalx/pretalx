# Kiểm thử Hộp đen hợp nhất — V2-219 (`ReviewViewSet.get_unversioned_serializer_class`)

- **File nguồn:** `src/pretalx/api/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_219_ReviewViewSet_get_unversioned_serializer_class.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.method | P1: thuộc SAFE_METHODS ("GET", "HEAD", "OPTIONS") → ReviewSerializer; P2: không thuộc SAFE_METHODS ("POST", "PUT", "PATCH", "DELETE") → ReviewWriteSerializer | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-219-BB-01` | Phân hoạch | self.request.method: P1 | self.request.method = "GET" | ReviewViewSet.get_unversioned_serializer_class(view_stub) | Trả về ReviewSerializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-219-BB-02` | Phân hoạch | self.request.method: P1 | self.request.method = "OPTIONS" | ReviewViewSet.get_unversioned_serializer_class(view_stub) | Trả về ReviewSerializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-219-BB-03` | Phân hoạch | self.request.method: P2 | self.request.method = "POST" | ReviewViewSet.get_unversioned_serializer_class(view_stub) | Trả về ReviewWriteSerializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-219-BB-04` | Phân hoạch | self.request.method: P2 | self.request.method = "PATCH" | ReviewViewSet.get_unversioned_serializer_class(view_stub) | Trả về ReviewWriteSerializer | Đúng như kết quả mong đợi | **Pass** |
