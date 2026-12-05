# Bộ kiểm thử Hộp đen hợp nhất — V2-344 (`TeamView.perform_delete`)

- **File nguồn:** `src/pretalx/orga/views/organiser.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_344_TeamView_perform_delete.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `warnings (từ check_access_permissions(self.request.organiser))` — Kiểu/bước: `collection / int (ε = 1 phần tử)`, `nom`: `kích thước giữa miền hợp lệ`, Biên & cận biên: số lượng phần tử vòng lặp for: 0 (biên), 1 và 2 (cận biên).
  - ``warnings` (từ `check_access_permissions(self.request.organiser)`)` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lượng phần tử vòng lặp `for`: `0` (biên), `1` và `2` (cận biên).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `warnings (từ check_access_permissions(self.request.organiser))` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: danh sách rỗng [] → không phát cảnh báo; P2: danh sách có >= 1 cặp (__, message) → phát messages.warning cho từng phần tử | Không có | số lượng phần tử vòng lặp for: 0 (biên), 1 và 2 (cận biên) |
| ``warnings` (từ `check_access_permissions(self.request.organiser)`)` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số lượng phần tử vòng lặp `for`: `0` (biên), `1` và `2` (cận biên) |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-344-BB-01` | Phân hoạch | warnings: P1 ([]) | self.object có log_action, invites.all().delete(), delete(); check_access_permissions trả về [] | view.perform_delete() | Ghi log "pretalx.team.delete", xóa invites, xóa team, gọi messages.success "The team was removed.", không gọi messages.warning, trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-344-BB-02` | Phân hoạch | warnings: P2 (2 cảnh báo) | check_access_permissions trả về [("c1", "Warn 1"), ("c2", "Warn 2")] | view.perform_delete() | Thực hiện đủ thao tác xóa + messages.success, gọi messages.warning lần lượt với "Warn 1" và "Warn 2", trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-344-BB-03` | Biên | len(warnings) = 0 (vòng lặp 0 lần) | check_access_permissions trả về [] | view.perform_delete() | Không gọi messages.warning; gọi messages.success; trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-344-BB-04` | Cận biên | len(warnings) = 1 (vòng lặp 1 lần) | check_access_permissions trả về [("k1", "Only warning")] | view.perform_delete() | Gọi messages.warning đúng 1 lần với "Only warning"; trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-344-BB-05` | Cận biên | len(warnings) = 2 (vòng lặp 2 lần) | check_access_permissions trả về [("k1", "W1"), ("k2", "W2")] | view.perform_delete() | Gọi messages.warning đúng 2 lần với "W1", "W2"; trả về True | Đúng như kết quả mong đợi | **Pass** |
