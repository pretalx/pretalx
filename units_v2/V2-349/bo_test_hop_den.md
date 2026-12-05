# Kiểm thử Hộp đen hợp nhất — V2-349 (`SpeakerPasswordReset.get_object`)

- **File nguồn:** `src/pretalx/orga/views/speaker.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_349_SpeakerPasswordReset_get_object.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Speaker.user (của đối tượng trả về bởi super().get_object()) | P1: speaker.user tồn tại (truthy) → trả về speaker | P2: speaker.user là None (falsy) → ném Http404 |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-349-BB-01` | Phân hoạch | speaker.user: P1 (tồn tại) | super().get_object() trả về speaker có user = User(pk=1) | view.get_object() | Trả về đúng đối tượng speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-349-BB-02` | Phân hoạch | speaker.user: P2 (None) | super().get_object() trả về speaker có user = None | view.get_object() | Ném ngoại lệ Http404 | Đúng như kết quả mong đợi | **Pass** |
