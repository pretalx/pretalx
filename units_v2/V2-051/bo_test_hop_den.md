# Bộ kiểm thử Hộp đen hợp nhất — V2-051 (`validate_image`)

- **File nguồn:** `src/pretalx/common/image.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_051_validate_image.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `f`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `f` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None → trả về None; P2: đối tượng có temporary_file_path() trỏ tới ảnh hợp lệ; P3: đối tượng có read() và seek() (reset về 0 trước và sau verify) với ảnh hợp lệ; P4: đối tượng có read() nhưng không có seek() với ảnh hợp lệ; P5: dict {"content": bytes} với ảnh hợp lệ | P6: ảnh gây DecompressionBombError/DecompressionBombWarning → ValidationError (quá nhiều pixel); P7: nội dung không phải ảnh / ảnh hỏng → ValidationError (invalid/corrupted image) | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-051-BB-01` | Phân hoạch | f: P1 | — | f=None | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-051-BB-02` | Phân hoạch | f: P2 | _open_image trả về ảnh hợp lệ | f có temporary_file_path() -> "/tmp/a.png" | Trả về None, gọi verify() | Đúng như kết quả mong đợi | **Pass** |
| `V2-051-BB-03` | Phân hoạch | f: P3 | _open_image trả về ảnh hợp lệ | f là BytesIO(b"img") (có read và seek) | Trả về None, f.seek(0) được gọi trước và sau verify | Đúng như kết quả mong đợi | **Pass** |
| `V2-051-BB-04` | Phân hoạch | f: P4 | _open_image trả về ảnh hợp lệ | f chỉ có read(), không có seek | Trả về None, không lỗi khi thiếu seek | Đúng như kết quả mong đợi | **Pass** |
| `V2-051-BB-05` | Phân hoạch | f: P5 | _open_image trả về ảnh hợp lệ | f={"content": b"img"} | Trả về None, đọc bytes từ f["content"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-051-BB-06` | Phân hoạch | f: P6 | _open_image ném Image.DecompressionBombError | f={"content": b"huge"} | Ném ValidationError chứa "very large number of pixels" | Đúng như kết quả mong đợi | **Pass** |
| `V2-051-BB-07` | Phân hoạch | f: P7 | _open_image ném OSError("bad") | f={"content": b"not-img"} | Ném ValidationError chứa "Upload a valid image" | Đúng như kết quả mong đợi | **Pass** |
