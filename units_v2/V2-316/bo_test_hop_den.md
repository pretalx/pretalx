# Bộ kiểm thử Hộp đen hợp nhất — V2-316 (`SpeakerTable.get_visible_submissions`)

- **File nguồn:** `src/pretalx/orga/tables/speaker.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_316_SpeakerTable_get_visible_submissions.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.paginated_rows` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `len(self.paginated_rows)`: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `record`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `record` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: đã có thuộc tính visible_submissions → trả về trực tiếp không prefetch; P2: chưa có thuộc tính visible_submissions và thuộc self.paginated_rows → gọi prefetch_related_objects rồi trả về | P3: chưa có visible_submissions và không nằm trong self.paginated_rows → AttributeError | Không có biên số – chỉ phân hoạch |
| `self.paginated_rows` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: danh sách có ≥ 1 dòng chứa record | P2: danh sách rỗng [] khi record chưa có visible_submissions → AttributeError | độ dài `len(self.paginated_rows)`: 0, 1, 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-316-BB-01` | Phân hoạch | record: P1 | record.visible_submissions = [sub1]; self.paginated_rows = [] | SpeakerTable.get_visible_submissions(self_gia, record) | Trả về [sub1], không gọi prefetch_related_objects | Đúng như kết quả mong đợi | **Pass** |
| `V2-316-BB-02` | Phân hoạch | record: P2; self.paginated_rows: P1 | record chưa có visible_submissions; self.paginated_rows = [row(record)]; stub prefetch_related_objects gán visible_submissions = [sub1, sub2] | SpeakerTable.get_visible_submissions(self_gia, record) | Gọi prefetch_related_objects đúng tham số submissions_for_user(event, user).order_by('title') và trả về [sub1, sub2] | Đúng như kết quả mong đợi | **Pass** |
| `V2-316-BB-03` | Phân hoạch | record: P3; self.paginated_rows: P2 | record chưa có visible_submissions; self.paginated_rows = [] | SpeakerTable.get_visible_submissions(self_gia, record) | Gọi prefetch_related_objects với [] và phát sinh AttributeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-316-BB-04` | Cận biên | len(self.paginated_rows) = 0 (min-1 cho tập chứa record) | record chưa có visible_submissions; self.paginated_rows = [] | SpeakerTable.get_visible_submissions(self_gia, record) | Gọi prefetch_related_objects với [] và phát sinh AttributeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-316-BB-05` | Biên | len(self.paginated_rows) = 1 (min chứa record) | record chưa có visible_submissions; self.paginated_rows = [row(record)] | SpeakerTable.get_visible_submissions(self_gia, record) | Prefetch danh sách 1 phần tử [record] và trả về record.visible_submissions | Đúng như kết quả mong đợi | **Pass** |
| `V2-316-BB-06` | Cận biên | len(self.paginated_rows) = 2 (min+1) | record chưa có visible_submissions; self.paginated_rows = [row(record), row(other)] | SpeakerTable.get_visible_submissions(self_gia, record) | Prefetch danh sách 2 phần tử [record, other] và trả về record.visible_submissions | Đúng như kết quả mong đợi | **Pass** |
