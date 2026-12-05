# Kiểm thử Hộp đen hợp nhất — V2-213 (`ReviewSerializer.to_representation`)

- **File nguồn:** `src/pretalx/api/serializers/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_213_ReviewSerializer_to_representation.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self._hide_reviewer_identity | P1: True (ẩn danh tính người đánh giá); P2: False (giữ nguyên "user") | — |
| Instance | P1: super().to_representation(instance) trả về dict có khóa "user"; P2: dict không có khóa "user" | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-213-BB-01` | Phân hoạch | _hide_reviewer_identity: P1; instance: P1 | super().to_representation trả về {"id": 1, "user": "alice", "score": 5} | serializer.to_representation(instance) với _hide_reviewer_identity=True | Trả về {"id": 1, "score": 5} (đã loại bỏ "user") | Đúng như kết quả mong đợi | **Pass** |
| `V2-213-BB-02` | Phân hoạch | _hide_reviewer_identity: P1; instance: P2 | super().to_representation trả về {"id": 1, "score": 5} (không có "user") | serializer.to_representation(instance) với _hide_reviewer_identity=True | Không lỗi KeyError, trả về {"id": 1, "score": 5} | Đúng như kết quả mong đợi | **Pass** |
| `V2-213-BB-03` | Phân hoạch | _hide_reviewer_identity: P2; instance: P1 | super().to_representation trả về {"id": 1, "user": "alice", "score": 5} | serializer.to_representation(instance) với _hide_reviewer_identity=False | Trả về {"id": 1, "user": "alice", "score": 5} (giữ nguyên "user") | Đúng như kết quả mong đợi | **Pass** |
