# Bộ kiểm thử Hộp đen hợp nhất — V2-189 (`UserEventPreferences.clear`)

- **File nguồn:** `src/pretalx/person/models/preferences.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_189_UserEventPreferences_clear.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `path (trạng thái (parent, key) từ self._retrieve_parent(path, create=False))`, `commit`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `path (trạng thái (parent, key) từ self._retrieve_parent(path, create=False))` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: parent là dict chứa key → xóa key khỏi parent; P2: parent là dict không chứa key → giữ nguyên parent | P3: parent không phải dict (None / giá trị vô hướng) → bỏ qua âm thầm | không có biên số – chỉ phân hoạch |
| `commit` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: False (mặc định) → không gọi self.save(); P2: True → gọi self.save() | không có | không có biên (bool) |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-189-BB-01` | Phân hoạch | path: P1; commit: P1 | parent = {"theme": "dark", "lang": "en"}, _retrieve_parent trả về (parent, "theme") | clear("ui.theme", commit=False) | "theme" bị xóa khỏi parent, "lang" giữ nguyên, không gọi save(), trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-189-BB-02` | Phân hoạch | path: P1; commit: P2 | parent = {"theme": "dark"}, _retrieve_parent trả về (parent, "theme") | clear("ui.theme", commit=True) | "theme" bị xóa khỏi parent, gọi save() đúng 1 lần, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-189-BB-03` | Phân hoạch | path: P2; commit: P1 | parent = {"lang": "en"}, _retrieve_parent trả về (parent, "missing") | clear("ui.missing") | parent giữ nguyên {"lang": "en"}, không gọi save(), trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-189-BB-04` | Phân hoạch | path: P3; commit: P1 | _retrieve_parent trả về (None, "x") | clear("invalid.path.x", commit=False) | Không ném lỗi, không gọi save(), trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-189-BB-05` | Phân hoạch | path: P3; commit: P2 | _retrieve_parent trả về ("not-a-dict", "x") | clear("scalar.x", commit=True) | Không ném lỗi, gọi save() đúng 1 lần, trả về None | Đúng như kết quả mong đợi | **Pass** |
