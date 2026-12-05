# Kiểm thử Hộp đen hợp nhất — V2-395 (`Submission.score_categories`)

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_395_Submission_score_categories.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.track | P1: None (không thuộc track nào); P2: đối tượng track cụ thể | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-395-BB-01` | Phân hoạch | self.track: P1 | self.event.score_categories.filter(...).order_by("id") được stub | track=None | Gọi filter(Q(limit_tracks__isnull=True), active=True).order_by("id") và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
| `V2-395-BB-02` | Phân hoạch | self.track: P2 | self.event.score_categories.filter(...).order_by("id") được stub | track=track_obj | Gọi filter(Q(limit_tracks__isnull=True) \| Q(limit_tracks__in=[track_obj]), active=True).order_by("id") và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
