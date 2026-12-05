# Kiểm thử Hộp đen hợp nhất — V2-051 (`validate_image`)

- **File nguồn:** `src/pretalx/common/image.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_051_validate_image.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| F | P1: None → trả về None; P2: đối tượng có temporary_file_path() trỏ tới ảnh hợp lệ; P3: đối tượng có read() và seek() (reset về 0 trước và sau verify) với ảnh hợp lệ; P4: đối tượng có read() nhưng không có seek() với ảnh hợp lệ; P5: dict {"content": bytes} với ảnh hợp lệ | P6: ảnh gây DecompressionBombError/DecompressionBombWarning → ValidationError (quá nhiều pixel); P7: nội dung không phải ảnh / ảnh hỏng → ValidationError (invalid/corrupted image) |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-051-BB-01` | Phân hoạch | f: P1 | — | f=None | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-051-BB-02` | Phân hoạch | f: P2 | _open_image trả về ảnh hợp lệ | f có temporary_file_path() -> "/tmp/a.png" | Trả về None, gọi verify() | Đúng như kết quả mong đợi | **Pass** |
| `V2-051-BB-03` | Phân hoạch | f: P3 | _open_image trả về ảnh hợp lệ | f là BytesIO(b"img") (có read và seek) | Trả về None, f.seek(0) được gọi trước và sau verify | Đúng như kết quả mong đợi | **Pass** |
| `V2-051-BB-04` | Phân hoạch | f: P4 | _open_image trả về ảnh hợp lệ | f chỉ có read(), không có seek | Trả về None, không lỗi khi thiếu seek | Đúng như kết quả mong đợi | **Pass** |
| `V2-051-BB-05` | Phân hoạch | f: P5 | _open_image trả về ảnh hợp lệ | f={"content": b"img"} | Trả về None, đọc bytes từ f["content"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-051-BB-06` | Phân hoạch | f: P6 | _open_image ném Image.DecompressionBombError | f={"content": b"huge"} | Ném ValidationError chứa "very large number of pixels" | Đúng như kết quả mong đợi | **Pass** |
| `V2-051-BB-07` | Phân hoạch | f: P7 | _open_image ném OSError("bad") | f={"content": b"not-img"} | Ném ValidationError chứa "Upload a valid image" | Đúng như kết quả mong đợi | **Pass** |
