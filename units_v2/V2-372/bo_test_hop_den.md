# Bộ kiểm thử Hộp đen hợp nhất — V2-372 (`update_unreleased_schedule_changes`)

- **File nguồn:** `src/pretalx/schedule/domain/changes.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_372_update_unreleased_schedule_changes.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `event`, `value`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng event hợp lệ (có wip_schedule, cache.set) | P2: event=None → AttributeError | không có biên số – chỉ phân hoạch |
| `value` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: None (mặc định) → xóa cache cũ, tính lại qua _get_boolean_changes và lưu cache; P2: True / False (khác None) → lưu thẳng vào cache, không tính lại | — | bool / None không có biên |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-372-BB-01` | Phân hoạch | event: P1; value: P1 (None) | Stub invalidate_cached_schedule_changes và _get_boolean_changes trả về True | update_unreleased_schedule_changes(event, value=None) | Gọi invalidate_cached_schedule_changes(event.wip_schedule), _get_boolean_changes(event.wip_schedule) và event.cache.set("has_unreleased_schedule_changes", True, 86400) | Đúng như kết quả mong đợi | **Pass** |
| `V2-372-BB-02` | Phân hoạch | event: P1; value: P2 (True) | Stub invalidate_cached_schedule_changes và _get_boolean_changes | update_unreleased_schedule_changes(event, value=True) | Không gọi 2 hàm tính lại; gọi event.cache.set("has_unreleased_schedule_changes", True, 86400) | Đúng như kết quả mong đợi | **Pass** |
| `V2-372-BB-03` | Phân hoạch | event: P1; value: P2 (False) | Stub invalidate_cached_schedule_changes và _get_boolean_changes | update_unreleased_schedule_changes(event, value=False) | Không gọi 2 hàm tính lại (lưu ý False is not None); gọi event.cache.set("has_unreleased_schedule_changes", False, 86400) | Đúng như kết quả mong đợi | **Pass** |
| `V2-372-BB-04` | Phân hoạch | event: P2 (None); value: P2 (True) | — | update_unreleased_schedule_changes(None, value=True) | Ném AttributeError | Đúng như kết quả mong đợi | **Pass** |
