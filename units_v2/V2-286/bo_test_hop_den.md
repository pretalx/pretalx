# Bộ kiểm thử Hộp đen hợp nhất — V2-286 (`activate_event`)

- **File nguồn:** `src/pretalx/event/domain/event.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_286_activate_event.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `event (trạng thái qua activation_blockers)`, `request`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event (trạng thái qua activation_blockers)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: không có điều kiện chặn (exceptions=[]) → kích hoạt, lưu, ghi log, trả về ([], extra_messages); P2: có điều kiện chặn (exceptions không rỗng) → từ chối kích hoạt, trả về (exceptions, []) | không có | không có biên số – chỉ phân hoạch |
| `request` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None (mặc định); P2: đối tượng request cụ thể (truyền tiếp vào activation_blockers) | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-286-BB-01` | Phân hoạch | event: P2 (bị chặn); request: P1 | activation_blockers trả về (['err1'], ['ignored']), event.is_public = False | activate_event(event, user=user) | Trả về (['err1'], []); event.is_public vẫn là False; không gọi save(), log_action() | Đúng như kết quả mong đợi | **Pass** |
| `V2-286-BB-02` | Phân hoạch | event: P1 (hợp lệ | có extra_messages); request: P1 | activation_blockers trả về ([], ['plugin ok']), event.is_public = False | activate_event(event, user=user) | Trả về ([], ['plugin ok']); event.is_public is True; gọi save() và log_action('pretalx.event.activate', person=user, orga=True, data={}) | **Đúng như kết quả mong đợi** |
| `V2-286-BB-03` | Phân hoạch | event: P1 (hợp lệ); request: P2 | activation_blockers trả về ([], []), event.is_public = False | activate_event(event, user=user, request=req) | activation_blockers được gọi với request=req, check=False; trả về ([], []); event.is_public is True | Đúng như kết quả mong đợi | **Pass** |
