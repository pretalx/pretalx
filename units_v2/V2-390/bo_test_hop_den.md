# Kiểm thử Hộp đen hợp nhất — V2-390 (`SubmissionQuerySet.with_current_slots`)

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_390_SubmissionQuerySet_with_current_slots.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event.current_schedule | P1: None (sự kiện chưa có lịch hiện tại); P2: đối tượng schedule hợp lệ có talks.select_related("room") | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-390-BB-01` | Phân hoạch | event.current_schedule: P1 | qs là QuerySet giả có prefetch_related | with_current_slots(qs | event(current_schedule=None)) | Trả về chính qs, không gọi prefetch_related | **Đúng như kết quả mong đợi** |
| `V2-390-BB-02` | Phân hoạch | event.current_schedule: P2 | event.current_schedule.talks.select_related("room") trả về talks_qs; models.Prefetch được stub | with_current_slots(qs | event) | Gọi talks.select_related("room"), tạo Prefetch("slots", queryset=talks_qs, to_attr="_prefetched_current_slots"), gọi và trả về qs.prefetch_related(...) | **Đúng như kết quả mong đợi** |
