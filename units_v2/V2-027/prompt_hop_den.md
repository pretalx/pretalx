# 1. NHIỆM VỤ

Bạn là kỹ sư kiểm thử phần mềm (Software Test Engineer). Dựa **duy nhất vào đặc tả hành vi** của unit ở mục 3, hãy thiết kế **MỘT (01) bộ test hộp đen duy nhất** (`bo_test_hop_den`) kết hợp giữa **Phân hoạch lớp tương đương yếu** và **Kiểm thử giá trị biên mạnh**:

1. Xác định ngắn gọn **kiểm thử biến đầu vào nào** (chỉ xét biến truyền vào, bỏ biến cục bộ trong thân hàm).
2. **Mục 1 — Phân tích giá trị biên (Biên mạnh)**: lập bảng riêng cho các biến đếm được / có thứ tự (nêu `nom`, bước `ε`, biên và 2 cận biên `{min-, min, min+, max-, max, max+}`), kèm 1 dòng ghi rõ các biến Bật/Tắt hoặc trạng thái còn lại không có biên số nên giữ ở mức bình thường `nom`.
3. **Mục 2 — Phân tích phân hoạch tương đương (Phân hoạch yếu)**: lập bảng riêng cho **toàn bộ** biến đầu vào (bao gồm cả biến đã xét biên ở Mục 1), chia vùng hợp lệ / không hợp lệ và chọn 1 giá trị đại diện giữa vùng.
4. **Mục 3 — Bảng Test Case Hộp đen hợp nhất**: gộp kết quả từ Mục 1 và Mục 2 thành **1 bảng duy nhất**, đánh mã `V2-027-BB-01`, `V2-027-BB-02`, ... (khử ca trùng).
5. Viết **1 file mã nguồn `pytest` duy nhất** tại `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_027_compute_signup_warnings.py` chạy độc lập trên mã nguồn gốc **pretalx** (không sửa mã nguồn `src/pretalx/`, không cấy lỗi).

- **Cách trình bày**: giải thích **ngắn gọn, dùng tiếng Việt dễ hiểu**, hạn chế thuật ngữ kỹ thuật chuyên sâu trong phần mô tả (vd: dùng *số ngôn ngữ*, *số loại bài nộp*, *chế độ ẩn danh*, *danh sách*, *bật/tắt* thay vì lặp lại từ chuyên ngành); chỉ giữ tên biến/hàm gốc khi cần đối chiếu ở cột `Input` hoặc code.
- **Nguyên tắc hộp đen tuyệt đối**: Không đọc cấu trúc `if`/`else`/`for` trong mã nguồn để thiết kế test hay suy `EO`. Mọi **Đầu ra mong muốn (`EO` — Expected Output)** phải suy trực tiếp từ đặc tả; **Đầu ra thực tế (`RO` — Real Output / Actual Output)** lấy từ kết quả chạy thật trên mã nguồn gốc.

---

# 2. CƠ SỞ LÝ THUYẾT & QUY ĐỊNH BẮT BUỘC (THEO CHƯƠNG 5 GIÁO TRÌNH)

## 2.1. Phạm vi biến được kiểm thử (1 dòng = 1 biến đơn)
- **Chỉ kiểm thử các biến đầu vào truyền vào hàm/phương thức**: tham số trong chữ ký `def ...(...)`, hoặc thuộc tính đầu vào gắn sẵn trên `self` / `event` / `request` / dữ liệu DB nền được nêu trong đặc tả.
- **Không** đưa **biến cục bộ khai báo hoặc tính toán bên trong thân hàm** làm biến phân hoạch/biên riêng.
- **Bắt buộc 1 dòng = 1 biến đầu vào duy nhất**: TUYỆT ĐỐI KHÔNG gộp 2 biến khác kiểu vào cùng 1 dòng (ví dụ: không gộp biến Bật/Tắt `is_orga` với biến số lượng `số ngôn ngữ` thành `is_orga & số ngôn ngữ`). Nếu biến số chỉ có tác dụng khi biến Bật/Tắt bật (vd `is_orga=True`), thì:
  - Biến Bật/Tắt nằm riêng ở Mục 2 (Phân hoạch) và đóng vai trò điều kiện nền (`Precondition`) khi xét biên.
  - Biến đếm được/số lượng nằm riêng ở Mục 1 (Phân tích biên) với kiểu số và bước nhảy chính xác.
- **Giá trị `nom` phải cụ thể**: TUYỆT ĐỐI KHÔNG ghi chung chung kiểu *"mức bình thường giữa vùng hợp lệ"* hay *"xem Precondition"*; phải ghi rõ giá trị cụ thể (ví dụ: `3 ngôn ngữ`, `500 byte`, `100 ký tự`, `2026-06-15`).
- **Mỗi file test (cả `bo_test_hop_den.md` lẫn docstring đầu file `.py`) bắt buộc nêu rõ**: đang kiểm thử biến đầu vào nào, kiểu dữ liệu & bước `ε`, giá trị chuẩn `nom` cụ thể, biến nào có biên / biến nào chỉ phân hoạch, và cách kết hợp bộ test.

## 2.2. Quy tắc xác định giá trị thông thường `nom` (Nominal Value — Mục 5.2.1)
- Với **mỗi biến đầu vào**, chọn đúng **1 giá trị `nom`** nằm an toàn **ở giữa miền hợp lệ** (không nằm tại biên hay sát biên), làm giá trị nền cho mọi biến không đang được kiểm tra:
  - **Miền đóng `[min, max]`**: lấy trung điểm `(min + max) / 2` (làm tròn đúng kiểu dữ liệu: `int` lấy nguyên, `float`/`Decimal` lấy 2 chữ số thập phân).
  - **Miền mở 1 phía (vd `x ≥ 1` hoặc độ dài chuỗi/danh sách không giới hạn trên)**: chọn 1 giá trị tiêu biểu an toàn, đủ xa biên (vd `5` cho số nguyên, `3` phần tử cho danh sách, `"sample_text"` cho chuỗi).
  - **Ngày (`date`) / Ngày giờ (`datetime`)**: chọn 1 mốc nằm giữa khoảng hợp lệ, đủ xa các mốc hạn chót.
  - **Kiểu `bool`, `Enum`, đối tượng (`Model`)**: chọn trạng thái mặc định hoặc trạng thái hợp lệ phổ biến nhất làm `nom`.

## 2.3. Quy tắc Kiểm thử Giá trị biên mạnh (Mục 5.2.2.1, Hình 5.4) & Bước nhảy `ε`
- **Biên mạnh (Robust Boundary Value Analysis)**: với mỗi biến đầu vào có miền xác định mang biên (số, độ dài chuỗi, kích thước tập hợp, ngày/giờ, số lần lặp có ngưỡng), tại mỗi mốc biên trong đặc tả (**không tự bịa thêm mốc**):
  - Với khoảng `[min, max]`: lấy đủ **6 điểm biên/cận biên** `{min-, min, min+, max-, max, max+}` (gồm cả 2 cận biên **bên ngoài miền xác định** `min-` và `max+` để kiểm tra xử lý ngoại lệ/đầu vào sai) kết hợp với `nom` → tối đa `1 + 6n` ca kiểm thử cho `n` biến có biên.
  - Với ngưỡng đơn `B` (chỉ có 1 mốc so sánh trong đặc tả): lấy đủ **3 điểm `{B - ε, B, B + ε}`** (đúng biên `B` và 2 cận biên hai phía).
- **Xử lý trường hợp đặc biệt & khử trùng lặp**:
  - Với kiểu `bool` (`True`/`False`) hoặc `Enum` rời rạc không có thứ tự số: **không có biên/cận biên** (Mục 5.2.1, tr. 125) — ghi rõ *"không có biên số – chỉ phân hoạch"*.
  - Nếu cận biên `B - ε` bất khả thi về cấu trúc dữ liệu (vd `len(list) = -1` khi biên `B = 0`), ghi rõ lý do trong bảng và chỉ xét `{0, 1}`. Nếu biên là `B = 1` trên độ dài/số lượng, bắt buộc xét đủ `{0, 1, 2}` (trừ khi DB/ORM cấm tuyệt đối `0` thì ghi rõ).
  - Nếu miền hẹp (vd `[1, 2]`) hoặc 2 mốc biên sát nhau làm trùng điểm, khử trùng lặp để mỗi điểm chỉ xuất hiện 1 lần.
- **Quy ước định dạng kiểu dữ liệu & bước nhảy `ε`**:

| Kiểu dữ liệu | Định dạng chuẩn | Bước nhảy `ε` | Quy tắc chọn `nom` | Bộ Biên mạnh `{B - ε, B, B + ε}` |
|---|---|---|---|---|
| **Số nguyên (`int`)** | Số nguyên (`-1`, `0`, `1`, `10`) | `ε = 1` | Trung điểm `(min+max)/2` hoặc giá trị xa biên (vd `5`) | `min-1, min, min+1, max-1, max, max+1` |
| **Số thực (`float` / `Decimal`)** | **2 chữ số sau dấu phẩy** (`0.00`, `2.25`) | `ε = 0.01` | Trung điểm làm tròn 2 chữ số (vd `0.50`) | `B - 0.01, B, B + 0.01` (nếu hằng nhiều chữ số như `0.03928`, lấy 2 cận biên 2 chữ số sát nhất `0.03` và `0.04`) |
| **Chuỗi (`str`)** | Chuỗi UTF-8 (`""`, `"a"`, `"abc"`) | `ε = 1` ký tự (hoặc `1` từ) | Chuỗi độ dài an toàn giữa miền | Độ dài `B - 1, B, B + 1` (bỏ `-1` nếu `B = 0`) |
| **Danh sách / Tập hợp / Từ điển (`list`, `set`, `dict`)** | Tập gọn (`[]`, `[x]`, `{}`) | `ε = 1` phần tử | Tập có số phần tử an toàn giữa miền (vd `3`) | Số phần tử `B - 1, B, B + 1` |
| **Ngày (`date`)** | `YYYY-MM-DD` (vd `2026-06-10`) | `ε = 1 ngày` | Ngày giữa khoảng hợp lệ | `B - 1 ngày, B, B + 1 ngày` |
| **Ngày giờ (`datetime`)** | `YYYY-MM-DD HH:MM:SS` (`UTC`, `@freeze_time`) | `ε = 1 giây` | Mốc giờ cách xa biên | `B - 1 giây, B, B + 1 giây` |
| **`bool` & `Enum` rời rạc** | `True`/`False` hoặc hằng `Enum` | Không áp dụng | Trạng thái mặc định/phổ biến nhất | Không có biên số – chỉ phân hoạch |
| **Đối tượng / Bản ghi (`Model` / `None`)** | Bản ghi hợp lệ hoặc `None` | `ε = 1` bản ghi (nếu đếm số lượng) | 1 bản ghi hợp lệ đầy đủ | `B - 1, B, B + 1` bản ghi (nếu có ngưỡng số lượng) |

## 2.4. Quy tắc Phân hoạch lớp tương đương yếu (Mục 5.3.1, 5.3.2.1 & 5.3.4)
- **Chia lớp tương đương**: chia miền đầu vào của mỗi biến thành các lớp **khác rỗng, đôi một rời nhau, hợp bằng toàn miền** đúng theo các mốc trong đặc tả (gồm các lớp **Hợp lệ** `P1, P2, ...` và các lớp **Không hợp lệ / ngoài miền xác định** `I1, I2, ...`).
- **Chọn giá trị đại diện (chọn ngẫu nhiên trong lớp)**: trong mỗi lớp tương đương, chọn ngẫu nhiên 1 giá trị đại diện nằm **an toàn ở giữa lớp** (cố tình tránh điểm biên vì biên đã được kiểm thử ở phần Biên mạnh).
- **Nguyên tắc Phân hoạch yếu**:
  - Mỗi **lớp hợp lệ** của mỗi biến phải xuất hiện **ít nhất 1 lần** trong bộ test (số ca tối thiểu cho phần hợp lệ = `max(số lớp hợp lệ của từng biến)` — ghép song song các lớp hợp lệ, hoặc ghép với `nom` của các biến khác).
  - Với các **lớp không hợp lệ** (Kinh nghiệm áp dụng, Mục 5.3.4, tr. 141): **mỗi ca kiểm thử chỉ chứa ĐÚNG 1 biến ở lớp không hợp lệ**, tất cả các biến còn lại giữ giá trị **`nom`** hợp lệ (tránh lỗi này che lỗi kia).

## 2.5. Cách kết hợp Phân hoạch yếu + Biên mạnh thành 1 bộ test duy nhất
1. **Ca cơ sở (`All-nom`)**: 1 ca kiểm thử mà mọi biến đầu vào đều nhận giá trị `nom`.
2. **Nhóm Phân hoạch yếu (Weak Robust ECT)**:
   - Sinh các ca phủ đủ mọi lớp hợp lệ còn chưa xuất hiện ở `All-nom` (mỗi lớp hợp lệ ≥ 1 lần).
   - Với mỗi lớp không hợp lệ chưa được phủ bởi cận biên ngoài miền (`min-`, `max+`), sinh 1 ca riêng với đúng 1 biến ở lớp không hợp lệ và các biến còn lại = `nom`.
3. **Nhóm Biên mạnh (Robust BVA — One-Factor-at-a-Time)**:
   - Với từng biến có biên, lần lượt đặt **1 biến** vào từng điểm `{min-, min, min+, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`), **tất cả các biến còn lại giữ nguyên `nom`** (nếu có ràng buộc liên biến từ đặc tả như `start < end`, ghi rõ vào cột `Precondition`).
   - Khử trùng lặp nếu một điểm cận biên ngoài miền đã trùng với lớp không hợp lệ ở bước 2.

## 2.6. Xử lý nghi ngờ mã nguồn có lỗi (`[NGHI LỖI]`)
- **Không sửa mã nguồn `src/pretalx/`**.
- Khi chạy thật cho `RO` khác `EO` suy từ đặc tả: giữ nguyên `EO` theo đặc tả, ghi rõ `RO` thực tế kèm `[NGHI LỖI: <lý do ngắn>]`, đánh cột `Result = Fail`, và trong `pytest` giữ nguyên `assert` theo `EO` (không bọc `xfail`, chỉ ghi chú `# NGHI LỖI: ...`) để kết quả chạy thật phản ánh đúng số ca `Pass / Fail`.

---

# 3. ĐẦU VÀO

## 3.1. Thông tin & Đặc tả unit
- Mã unit: `V2-027`
- Tên unit: `compute_signup_warnings`
- Lô phân hệ: `V(G) 5+`
- Tệp nguồn: `src/pretalx/schedule/domain/warnings.py`
- File test đích (duy nhất cho Hộp đen): `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_027_compute_signup_warnings.py`

```markdown
### V2-027 `compute_signup_warnings`
`schedule/domain/warnings.py:353-449` · hàm · V(G) 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `schedule.talks` (nhóm `no_capacity_slots`) | tham số `schedule` | QuerySet[TalkSlot] | rỗng hoặc danh sách slot yêu cầu đăng ký nhưng cả `submission.attendee_signup_capacity` và `room.capacity` đều `None` |
| `schedule.talks` (nhóm `scheduled_slots`) | tham số `schedule` | QuerySet[TalkSlot] | rỗng hoặc danh sách slot yêu cầu đăng ký có `room.capacity` (int), `submission.attendee_signup_capacity` (`int`/`None`), `_annotated_confirmed_signup_count` (int) |
| `schedule.previous_schedule` | tham số `schedule` | Schedule / `None` | `None` hoặc lịch trước đó có `scheduled_talks` (tập `submission_id` trước đó so với tập `submission_id` hiện tại xác định `dropped_ids`, và các submission bị loại có số đăng ký > 0 hay = 0) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn trả về `dict` gồm 4 khóa | `signup_room_too_large`, `signup_no_capacity`, `signup_overfull`, `signup_dropped_with_attendees` |
| Có slot trong `no_capacity_slots` | Thêm `{"submission": slot.submission, "slot": slot}` vào `signup_no_capacity` |
| Slot có `room_capacity > current_capacity` (với `current_capacity = explicit_capacity` nếu khác `None`, ngược lại `room_capacity`) | Thêm `{"submission", "slot", "room_capacity", "current_capacity"}` vào `signup_room_too_large` |
| Slot có `signup_count > room_capacity` | Thêm `{"submission", "slot", "room_capacity", "signup_count"}` vào `signup_overfull` |
| `previous_schedule` khác `None`, có `dropped_ids`, và có submission bị loại có `_annotated_confirmed_signup_count > 0` | Thêm `{"submission": submission, "signup_count": signup_count}` vào `signup_dropped_with_attendees` |

```

## 3.2. Cách gọi unit và công cụ dựng dữ liệu sẵn có
- Đường dẫn import: `pretalx.schedule.domain.warnings`
- Chữ ký gọi: `def compute_signup_warnings(schedule) -> dict`
- Lưu ý môi trường & dữ liệu: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.schedule.domain.warnings import compute_signup_warnings; compute_signup_warnings(...)`
- Số lời gọi cần thay bằng stub: `8` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): annotate_slot_requires_signup(no_capacity_slots).filter, annotate_slot_confirmed_signup_count(annotate_slot_requires…, annotate_slot_requires_signup, annotate_slot_confirmed_signup_count, annotate_confirmed_signup_count(Submission.objects.filter(p…, annotate_confirmed_signup_count | truy cập CSDL qua ORM/transaction (thay bằng stub): Submission.objects.filter(pk__in=dropped_ids).select_related, Submission.objects.filter | gọi trên tham số đầu vào (driver truyền đối tượng giả): schedule.talks.filter(submission__isnull=False, submission_…, schedule.talks.filter(submission__isnull=False, room__isnul…, schedule.talks.filter

- Công cụ sẵn có: `SimpleNamespace`, `MagicMock`, `monkeypatch`, `RequestFactory`, `tests.factories`, `tests.utils`, `@freeze_time("YYYY-MM-DD HH:MM:SS")`. Gắn `@pytest.mark.django_db` nếu test chạm DB.

---

# 4. YÊU CẦU ĐỐI VỚI BỘ TEST HỘP ĐEN HỢP NHẤT

1. **Chỉ 1 bộ test hộp đen duy nhất** (`bo_test_hop_den.md`, `bo_test_hop_den.csv`, `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_027_compute_signup_warnings.py`) kết hợp đầy đủ **Phân hoạch yếu + Biên mạnh** (không tách rời thành 2 bộ).
2. **Chỉ kiểm thử biến đầu vào truyền vào** (không xét biến cục bộ).
3. **Ghi rõ "Kiểm thử biến gì, như thế nào"** ở đầu `bo_test_hop_den.md` và trong docstring đầu file `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_027_compute_signup_warnings.py`.
4. **Đánh mã & khớp 1–1**: `V2-027-BB-01`, `V2-027-BB-02`, ... (thứ tự: All-nom / Phân hoạch yếu → Biên mạnh & Cận biên); mỗi dòng trong bảng ứng đúng 1 lượt chạy `pytest`.
5. **Độc lập hoàn toàn với `src/tests/`**, không dùng dấu `...` thay cho dữ liệu/code thiếu.

---

# 5. KẾT QUẢ CẦN TRẢ VỀ (NGẮN GỌN, ÍT THUẬT NGỮ KỸ THUẬT)

**Mục 1 — Phân tích giá trị biên (Biên mạnh & cận biên)**
- Nêu ngắn gọn: biến nào đếm được / có mốc số nên xét biên mạnh (giữ biến khác ở mức bình thường `nom`); các biến Bật/Tắt hoặc trạng thái còn lại không có biên số nên giữ cố định ở `nom`.

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên (`min-, min, min+, max-, max, max+`) |
|---|---|---|---|
| `<Tên dễ hiểu (tên biến)>` | `<Số nguyên, ε = 1>` | `<giá trị nom>` | `<các mốc biên và 2 cận biên>` |

*(Nếu hàm không có biến nào mang mốc số, ghi 1 dòng: "Không có biến mang biên số — các biến đầu vào chỉ áp dụng phân hoạch tương đương ở Mục 2.")*

**Mục 2 — Phân tích phân hoạch tương đương (Phân hoạch yếu — toàn bộ biến đầu vào)**

| Biến đầu vào | Vùng hợp lệ (kèm giá trị đại diện) | Vùng không hợp lệ |
|---|---|---|
| `<Tên dễ hiểu (tên biến)>` | `P1: ...; P2: ...` | `I1: ...` hoặc `—` |

**Mục 3 — Bảng Test Case Hộp đen hợp nhất (1 bộ duy nhất)**

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-027-BB-01` | `Phân hoạch` / `Biên` / `Cận biên` | `<biến & vùng/biên>` | `<điều kiện nền / biến khác = nom>` | `<dữ liệu gọi hàm>` | `<kết quả mong muốn theo đặc tả>` | *(điền sau khi chạy)* | *(Pass / Fail)* |

**Mục 4 — File test Pytest duy nhất**: đầy đủ docstring ngắn gọn đầu file (nêu biến kiểm thử) và mã Python hoàn chỉnh, dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_027_compute_signup_warnings.py`.
