# Kiểm thử Hộp đen hợp nhất — V2-252 (`FetchModeMixin.get_queryset`)

- **File nguồn:** `src/pretalx/common/models/managers.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_252_FetchModeMixin_get_queryset.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Settings.FETCH_MODE_RAISE | P1: True (áp dụng qs.fetch_mode(models.FETCH_RAISE)); P2: False (giữ nguyên qs) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-252-BB-01` | Phân hoạch | FETCH_MODE_RAISE: P1 | settings.FETCH_MODE_RAISE = True, lớp cha trả về stub qs | manager.get_queryset() | Gọi qs.fetch_mode(models.FETCH_RAISE) và trả về kết quả từ .fetch_mode | Đúng như kết quả mong đợi | **Pass** |
| `V2-252-BB-02` | Phân hoạch | FETCH_MODE_RAISE: P2 | settings.FETCH_MODE_RAISE = False, lớp cha trả về stub qs | manager.get_queryset() | Không gọi qs.fetch_mode(...), trả về nguyên qs | Đúng như kết quả mong đợi | **Pass** |
