# Kiểm thử Hộp đen hợp nhất — V2-296 (`clean_cached_files`)

- **File nguồn:** `src/pretalx/event/receivers.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_296_clean_cached_files.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Tập CachedFile hết hạn (expires < now()) | Số lượng phần tử (bước nhảy 1) | kích thước giữa miền hợp lệ | số lượng tệp hết hạn trong vòng lặp: 0, 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Sender.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tập CachedFile hết hạn (expires < now()) | P1: rỗng (0 tệp hết hạn) → không xóa tệp nào; P2: không rỗng (>= 1 tệp hết hạn) → gọi cf.delete() cho từng tệp | không có |
| Sender | P1: None hoặc đối tượng bất kỳ | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-296-BB-01` | Phân hoạch | CachedFile hết hạn: P1; sender: P1 | Cố định now() = 2026-06-01 12:00:00 UTC; CachedFile.objects.filter(expires__lt=fixed_now) trả về []; cache không khóa | clean_cached_files(sender=None) | Trả về None; filter được gọi với expires__lt=fixed_now; không gọi delete() | Đúng như kết quả mong đợi | **Pass** |
| `V2-296-BB-02` | Phân hoạch | CachedFile hết hạn: P2; sender: P1 | Cố định now() = 2026-06-01 12:00:00 UTC; CachedFile.objects.filter(expires__lt=fixed_now) trả về [cf1, cf2]; cache không khóa | clean_cached_files(sender=None) | Trả về None; cf1.delete() và cf2.delete() đều được gọi đúng 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-296-BB-03` | Biên | số CachedFile hết hạn = 0 | CachedFile.objects.filter(expires__lt=fixed_now) trả về [] | clean_cached_files(sender=None) | Không gọi delete(), trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-296-BB-04` | Cận biên | số CachedFile hết hạn = 1 | CachedFile.objects.filter(expires__lt=fixed_now) trả về [cf1] | clean_cached_files(sender=None) | Gọi cf1.delete() đúng 1 lần, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-296-BB-05` | Cận biên | số CachedFile hết hạn = 2 | CachedFile.objects.filter(expires__lt=fixed_now) trả về [cf1, cf2] | clean_cached_files(sender=None) | Gọi cf1.delete() và cf2.delete() mỗi cái 1 lần, trả về None | Đúng như kết quả mong đợi | **Pass** |
