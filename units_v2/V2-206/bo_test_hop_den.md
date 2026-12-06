# Kiểm thử Hộp đen hợp nhất — V2-206 (`SpeakerList.get_queryset`)

- **File nguồn:** `src/pretalx/agenda/views/speaker.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_206_SpeakerList_get_queryset.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Từ khóa tìm kiếm (self.request.GET.get('q')) | Độ dài chuỗi (bước nhảy 1 ký tự) | 5 ký tự ('alice') | 0 (''), 1 ('a') (không thể < 0) |

*Các biến còn lại chỉ là đối tượng ngữ cảnh (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Sự kiện hiện tại (self.request.event).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Sự kiện hiện tại (self.request.event) | P1: sự kiện hợp lệ → truy vấn danh sách diễn giả và bài nói của sự kiện | không có |
| Từ khóa tìm kiếm (self.request.GET.get('q')) | P1: không có hoặc rỗng (None hoặc '') → không lọc thêm; P2: chuỗi khác rỗng ('alice') → lọc theo tên diễn giả | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-206-BB-01` | Phân hoạch | event: P1; q: P1 (không có) | self.request.GET = {} | SpeakerList.get_queryset(view) | Trả về qs đã order_by + prefetch_related, không gọi filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-206-BB-02` | Phân hoạch | event: P1; q: P2 (khác rỗng) | self.request.GET = {'q': 'alice'} | SpeakerList.get_queryset(view) | Gọi qs.filter(effective_name__icontains='alice') và trả về qs đã lọc | Đúng như kết quả mong đợi | **Pass** |
| `V2-206-BB-03` | Biên | len(q) = 0 ('') | self.request.GET = {'q': ''} | SpeakerList.get_queryset(view) | Không gọi filter; trả về queryset gốc | Đúng như kết quả mong đợi | **Pass** |
| `V2-206-BB-04` | Cận biên | len(q) = 1 ('a') | self.request.GET = {'q': 'a'} | SpeakerList.get_queryset(view) | Gọi filter(effective_name__icontains='a') và trả về queryset đã lọc | Đúng như kết quả mong đợi | **Pass** |
