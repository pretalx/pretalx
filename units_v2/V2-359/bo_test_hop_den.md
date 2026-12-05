# Bộ kiểm thử Hộp đen hợp nhất — V2-359 (`submitters_for_event`)

- **File nguồn:** `src/pretalx/person/domain/queries/profile.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_359_submitters_for_event.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `event`, `include_bare`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng Event có submissions.all() | P2: None (không có submissions) → AttributeError | không có biên số – chỉ phân hoạch |
| `include_bare` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: False (mặc định) → chỉ lọc Q(submissions__in=...); P2: True → gộp thêm Q(submissions__isnull=True, origin__in=(ORGA, IMPORT)) | không có | không có biên số – chỉ phân hoạch (bool) |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-359-BB-01` | Phân hoạch | event: P1; include_bare: P1 | SpeakerProfile.objects.filter được stub trả về fake queryset ghi nhận chuỗi gọi | submitters_for_event(event) (include_bare=False) | filter nhận Q(submissions__in=subs) và event=event; gọi select_related("event", "user", "profile_picture"), order_by("id"), distinct() | Đúng như kết quả mong đợi | **Pass** |
| `V2-359-BB-02` | Phân hoạch | event: P1; include_bare: P2 | SpeakerProfile.objects.filter được stub | submitters_for_event(event, include_bare=True) | filter nhận Q(submissions__in=subs) \| Q(submissions__isnull=True, origin__in=(ORGA, IMPORT)) và event=event; gọi đầy đủ select_related, order_by("id"), distinct() | Đúng như kết quả mong đợi | **Pass** |
| `V2-359-BB-03` | Phân hoạch | event: P2 | Không cần stub | submitters_for_event(None) | Ném AttributeError | Đúng như kết quả mong đợi | **Pass** |
