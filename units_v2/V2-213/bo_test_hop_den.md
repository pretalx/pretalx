# Bộ kiểm thử Hộp đen hợp nhất — V2-213 (`ReviewSerializer.to_representation`)

- **File nguồn:** `src/pretalx/api/serializers/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_213_ReviewSerializer_to_representation.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self._hide_reviewer_identity`, `instance`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self._hide_reviewer_identity` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (ẩn danh tính người đánh giá); P2: False (giữ nguyên "user") | — | không có biên số – chỉ phân hoạch (bool) |
| `instance` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: super().to_representation(instance) trả về dict có khóa "user"; P2: dict không có khóa "user" | — | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-213-BB-01` | Phân hoạch | _hide_reviewer_identity: P1; instance: P1 | super().to_representation trả về {"id": 1, "user": "alice", "score": 5} | serializer.to_representation(instance) với _hide_reviewer_identity=True | Trả về {"id": 1, "score": 5} (đã loại bỏ "user") | Đúng như kết quả mong đợi | **Pass** |
| `V2-213-BB-02` | Phân hoạch | _hide_reviewer_identity: P1; instance: P2 | super().to_representation trả về {"id": 1, "score": 5} (không có "user") | serializer.to_representation(instance) với _hide_reviewer_identity=True | Không lỗi KeyError, trả về {"id": 1, "score": 5} | Đúng như kết quả mong đợi | **Pass** |
| `V2-213-BB-03` | Phân hoạch | _hide_reviewer_identity: P2; instance: P1 | super().to_representation trả về {"id": 1, "user": "alice", "score": 5} | serializer.to_representation(instance) với _hide_reviewer_identity=False | Trả về {"id": 1, "user": "alice", "score": 5} (giữ nguyên "user") | Đúng như kết quả mong đợi | **Pass** |
