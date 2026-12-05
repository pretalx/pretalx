# Bộ kiểm thử Hộp đen hợp nhất — V2-097 (`AccessCodeSendForm.__init__`)

- **File nguồn:** `src/pretalx/submission/interfaces/forms/access_code.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_097_AccessCodeSendForm___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `instance.tracks.all()` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lượng track: `0` (Biên), `1` (Cận biên), `2` (Cận biên).
  - `instance.submission_types.all()` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lượng loại bài: `0` (Biên), `1` (Cận biên), `2` (Cận biên).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `instance.valid_until`, `kwargs["initial"]`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `instance.tracks.all()` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng ([]); P2: không rỗng (≥1 track) | — | số lượng track: `0` (Biên), `1` (Cận biên), `2` (Cận biên) |
| `instance.submission_types.all()` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng ([]); P2: không rỗng (≥1 loại bài) | — | số lượng loại bài: `0` (Biên), `1` (Cận biên), `2` (Cận biên) |
| `instance.valid_until` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: None (không ghi hạn); P2: đối tượng datetime (ghi hạn YYYY-MM-DD HH:MM) | — | Không có biên số – chỉ phân hoạch |
| `kwargs["initial"]` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: không truyền ({}); P2: truyền sẵn dict có khóa khác (giữ nguyên khóa cũ + thêm subject, text) | — | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-097-BB-01` | Phân hoạch | tracks: P1; submission_types: P1; valid_until: P1 (None); initial: P1 | Stub get_mail_context, truncate_subject, format_map, forms.Form.__init__ | tracks=[], submission_types=[], valid_until=None | initial["text"] chứa câu chung "submit a proposal to our CfP.", không chứa câu track/type/valid_until | Đúng như kết quả mong đợi | **Pass** |
| `V2-097-BB-02` | Phân hoạch | tracks: P2; submission_types: P1; valid_until: P1 | Stub phụ thuộc | tracks=[Track("Security")], submission_types=[], valid_until=None | initial["text"] chứa "track(s): Security.", không chứa câu chung và không chứa câu session type | Đúng như kết quả mong đợi | **Pass** |
| `V2-097-BB-03` | Phân hoạch | tracks: P1; submission_types: P2; valid_until: P2 | Stub phụ thuộc | tracks=[], submission_types=[Type("Talk")], valid_until=2026-06-15 14:30:00 | initial["text"] chứa "session type(s): Talk." và "valid until 2026-06-15 14:30.", không chứa câu chung | Đúng như kết quả mong đợi | **Pass** |
| `V2-097-BB-04` | Phân hoạch | tracks: P2; submission_types: P2; valid_until: P2; initial: P2 | initial={"to": "user@example.com"} | tracks=[T1, T2], submission_types=[S1, S2], valid_until=2026-12-31 23:59:00, initial={"to": "user@example.com"} | initial giữ nguyên "to", chứa cả danh sách tracks ("T1, T2"), session types ("S1, S2"), "valid until 2026-12-31 23:59.", không chứa câu chung | Đúng như kết quả mong đợi | **Pass** |
| `V2-097-BB-05` | Biên | len(tracks) == 0, len(submission_types) == 0 | valid_until=None | tracks=[], submission_types=[] | Không liệt kê track hay session type; có câu chung "submit a proposal to our CfP." | Đúng như kết quả mong đợi | **Pass** |
| `V2-097-BB-06` | Cận biên | len(tracks) == 1 (0 + 1) | submission_types=[], valid_until=None | tracks=[Track("A")] | Chứa "track(s): A." (không có dấu phẩy) | Đúng như kết quả mong đợi | **Pass** |
| `V2-097-BB-07` | Cận biên | len(tracks) == 2 (1 + 1) | submission_types=[], valid_until=None | tracks=[Track("A"), Track("B")] | Chứa "track(s): A, B." (nối bằng ", ") | Đúng như kết quả mong đợi | **Pass** |
| `V2-097-BB-08` | Cận biên | len(submission_types) == 1 (0 + 1) | tracks=[], valid_until=None | submission_types=[Type("Talk")] | Chứa "session type(s): Talk." (không có dấu phẩy) | Đúng như kết quả mong đợi | **Pass** |
| `V2-097-BB-09` | Cận biên | len(submission_types) == 2 (1 + 1) | tracks=[], valid_until=None | submission_types=[Type("Talk"), Type("Workshop")] | Chứa "session type(s): Talk, Workshop." (nối bằng ", ") | Đúng như kết quả mong đợi | **Pass** |
