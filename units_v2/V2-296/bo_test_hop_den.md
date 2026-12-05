# Bộ kiểm thử Hộp đen hợp nhất — V2-296 (`clean_cached_files`)

- **File nguồn:** `src/pretalx/event/receivers.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_296_clean_cached_files.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `Tập CachedFile hết hạn (expires < now())` — Kiểu/bước: `collection / int (ε = 1 phần tử)`, `nom`: `kích thước giữa miền hợp lệ`, Biên & cận biên: số lượng tệp hết hạn trong vòng lặp: 0, 1, 2.
  - `Tập `CachedFile` hết hạn (`expires < now()`)` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lượng tệp hết hạn trong vòng lặp: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `sender`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `Tập CachedFile hết hạn (expires < now())` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: rỗng (0 tệp hết hạn) → không xóa tệp nào; P2: không rỗng (>= 1 tệp hết hạn) → gọi cf.delete() cho từng tệp | không có | số lượng tệp hết hạn trong vòng lặp: 0, 1, 2 |
| `sender` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: None hoặc đối tượng bất kỳ | không có | Không có biên số – chỉ phân hoạch |
| `Tập `CachedFile` hết hạn (`expires < now()`)` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số lượng tệp hết hạn trong vòng lặp: 0, 1, 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-296-BB-01` | Phân hoạch | CachedFile hết hạn: P1; sender: P1 | Cố định now() = 2026-06-01 12:00:00 UTC; CachedFile.objects.filter(expires__lt=fixed_now) trả về []; cache không khóa | clean_cached_files(sender=None) | Trả về None; filter được gọi với expires__lt=fixed_now; không gọi delete() | Đúng như kết quả mong đợi | **Pass** |
| `V2-296-BB-02` | Phân hoạch | CachedFile hết hạn: P2; sender: P1 | Cố định now() = 2026-06-01 12:00:00 UTC; CachedFile.objects.filter(expires__lt=fixed_now) trả về [cf1, cf2]; cache không khóa | clean_cached_files(sender=None) | Trả về None; cf1.delete() và cf2.delete() đều được gọi đúng 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-296-BB-03` | Biên | số CachedFile hết hạn = 0 | CachedFile.objects.filter(expires__lt=fixed_now) trả về [] | clean_cached_files(sender=None) | Không gọi delete(), trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-296-BB-04` | Cận biên | số CachedFile hết hạn = 1 | CachedFile.objects.filter(expires__lt=fixed_now) trả về [cf1] | clean_cached_files(sender=None) | Gọi cf1.delete() đúng 1 lần, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-296-BB-05` | Cận biên | số CachedFile hết hạn = 2 | CachedFile.objects.filter(expires__lt=fixed_now) trả về [cf1, cf2] | clean_cached_files(sender=None) | Gọi cf1.delete() và cf2.delete() mỗi cái 1 lần, trả về None | Đúng như kết quả mong đợi | **Pass** |
