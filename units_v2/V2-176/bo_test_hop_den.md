# Bộ kiểm thử Hộp đen hợp nhất — V2-176 (`TrackView.get_generic_title`)

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_176_TrackView_get_generic_title.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-176-BB-01` | Phân hoạch yếu | instance: P1; self.action: P2 | self.action="update" | instance=SimpleNamespace(name="Security") | f"{phrases.submission.track} {phrases.base.quotation_open}Security{phrases.base.quotation_close}" | Đúng như kết quả mong đợi | **Pass** |
| `V2-176-BB-02` | Phân hoạch yếu | instance: P2; self.action: P1 | self.action="create" | instance=None | "New track" (_("New track")) | Đúng như kết quả mong đợi | **Pass** |
| `V2-176-BB-03` | Phân hoạch yếu | instance: P2; self.action: P2 | self.action="list" | instance=None | "Tracks" (_("Tracks")) | Đúng như kết quả mong đợi | **Pass** |
