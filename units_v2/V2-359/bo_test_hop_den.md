# Kiểm thử Hộp đen hợp nhất — V2-359 (`submitters_for_event`)

- **File nguồn:** `src/pretalx/person/domain/queries/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_359_submitters_for_event.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event | P1: đối tượng Event có submissions.all() | P2: None (không có submissions) → AttributeError |
| Include_bare | P1: False (mặc định) → chỉ lọc Q(submissions__in=...); P2: True → gộp thêm Q(submissions__isnull=True, origin__in=(ORGA, IMPORT)) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-359-BB-01` | Phân hoạch | event: P1; include_bare: P1 | SpeakerProfile.objects.filter được stub trả về fake queryset ghi nhận chuỗi gọi | submitters_for_event(event) (include_bare=False) | filter nhận Q(submissions__in=subs) và event=event; gọi select_related("event", "user", "profile_picture"), order_by("id"), distinct() | Đúng như kết quả mong đợi | **Pass** |
| `V2-359-BB-02` | Phân hoạch | event: P1; include_bare: P2 | SpeakerProfile.objects.filter được stub | submitters_for_event(event, include_bare=True) | filter nhận Q(submissions__in=subs) \| Q(submissions__isnull=True, origin__in=(ORGA, IMPORT)) và event=event; gọi đầy đủ select_related, order_by("id"), distinct() | Đúng như kết quả mong đợi | **Pass** |
| `V2-359-BB-03` | Phân hoạch | event: P2 | Không cần stub | submitters_for_event(None) | Ném AttributeError | Đúng như kết quả mong đợi | **Pass** |
