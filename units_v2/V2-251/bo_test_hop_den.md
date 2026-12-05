# Bộ kiểm thử Hộp đen hợp nhất — V2-251 (`ActivityLog.detail_url`)

- **File nguồn:** `src/pretalx/common/models/log.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_251_ActivityLog_detail_url.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.event`, `self.pk`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.event` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: đối tượng có slug (khác None) → trả về URL chi tiết lịch sử sự kiện orga:event.history.detail; P2: None → trả về URL chi tiết log quản trị orga:admin.log.detail | không có | không có biên số – chỉ phân hoạch |
| `self.pk` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: số nguyên dương (vd: 1, 42) | P2: None (không khớp regex URL int:pk → NoReverseMatch) | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-251-BB-01` | Phân hoạch | self.event: P1; self.pk: P1 | self_stub = SimpleNamespace(event=SimpleNamespace(slug="demo"), pk=42) | ActivityLog.detail_url.func(self_stub) | Bằng reverse("orga:event.history.detail", kwargs={"event": "demo", "pk": 42}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-251-BB-02` | Phân hoạch | self.event: P2; self.pk: P1 | self_stub = SimpleNamespace(event=None, pk=7) | ActivityLog.detail_url.func(self_stub) | Bằng reverse("orga:admin.log.detail", kwargs={"pk": 7}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-251-BB-03` | Phân hoạch | self.event: P2; self.pk: P2 (Invalid) | self_stub = SimpleNamespace(event=None, pk=None) | ActivityLog.detail_url.func(self_stub) | Ném NoReverseMatch | Đúng như kết quả mong đợi | **Pass** |
