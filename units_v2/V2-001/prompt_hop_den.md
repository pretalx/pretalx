# 1. NHIỆM VỤ

Bạn là kỹ sư kiểm thử phần mềm. Dựa vào **đặc tả hành vi** của unit ở mục 3, hãy:
1. Lập **bảng phân hoạch tương đương và giá trị biên**.
2. Thiết kế **bảng test case hộp đen** đánh mã `V2-001-BB-01`, `V2-001-BB-02`, ...
3. Viết **mã nguồn kiểm thử bằng `pytest`** (công cụ chạy test tự động của Python) chạy được trên dự án **pretalx**.

- Không dùng cấu trúc `if`/`else`/`for` bên trong hàm để thiết kế test. Mọi test case phải xuất phát từ đầu vào, miền giá trị và kết quả mong đợi trong đặc tả.

---

# 2. KHÁI NIỆM

- **Phạm vi biến được kiểm thử (áp dụng cho cả Phân hoạch và Biên)**:
  - **Chỉ phân hoạch và chọn giá trị biên trên các biến đầu vào truyền vào hàm/phương thức** (các tham số trong chữ ký `def ...(...)`, hoặc thuộc tính đầu vào gắn sẵn trên `self` / `request` truyền vào).
  - **Không** đưa các **biến cục bộ được khai báo hoặc tính toán bên trong thân hàm** (ví dụ biến trung gian `delta`, `diff`, `count`, `deadline` cục bộ...) làm biến phân hoạch/biên riêng. Nếu hàm so sánh hiệu hoặc tổng của hai biến đầu vào, hãy biểu diễn và chọn giá trị trực tiếp trên các **biến đầu vào truyền vào**.
- **Phân hoạch tương đương (kiểu phân hoạch yếu)**:
  - Chia miền giá trị của **từng biến đầu vào truyền vào** thành các nhóm (gọi là **lớp**): lớp **hợp lệ** (hàm chấp nhận và xử lý được) và lớp **không hợp lệ** (hàm báo lỗi, từ chối hoặc ngoài phạm vi cho phép).
  - Trong cùng một lớp, các giá trị được coi là cho cách xử lý giống nhau nên chỉ cần chọn một giá trị đại diện.
  - Đánh ký hiệu từng lớp là `P1, P2, ...` cho mỗi biến để đối chiếu với bảng test case.
  - Với **phân hoạch yếu**: mỗi lớp hợp lệ chỉ cần xuất hiện trong **ít nhất một** test case (có thể ghép nhiều biến hợp lệ vào cùng một test case để tránh quá nhiều tổ hợp); mỗi lớp không hợp lệ hoặc tình huống báo lỗi nên kiểm tra riêng từng trường hợp để lỗi này không che mất lỗi kia.
- **Kiểm thử giá trị biên và cận biên (gộp chung trong Bộ test Biên)**:
  - Lỗi thường nằm ở mép của miền giá trị (như `0`, `1`, rỗng, đúng bằng hạn chót, giá trị nhỏ nhất `min` / lớn nhất `max`).
  - **Biên**: giá trị nằm đúng trên ranh giới (`min`, `max`, `0`, đúng bằng ngưỡng/hạn chót).
  - **Cận biên**: giá trị nằm ngay sát hai bên ranh giới theo đúng **bước nhảy của kiểu dữ liệu** (`min - bước`, `min + bước`, `max - bước`, `max + bước`).
  - Nếu đầu vào chỉ là `bool` hoặc danh sách lựa chọn rời rạc không có thứ tự số lượng/thời gian thì ghi rõ *"không có biên số – chỉ phân hoạch"*.
- **Quy định định dạng kiểu dữ liệu và bước nhảy cận biên**:

| Kiểu dữ liệu | Định dạng chuẩn | Bước nhảy cận biên | Bộ giá trị biên / cận biên tiêu chuẩn |
|---|---|---|---|
| **Số nguyên (`int`)** | Số nguyên không phần thập phân (`-1`, `0`, `1`, `10`) | `±1` | `min - 1`, `min`, `min + 1`, `nom`, `max - 1`, `max`, `max + 1` |
| **Số thực (`float` / `Decimal`)** | **2 chữ số sau dấu phẩy** (`0.00`, `2.25`, `1.00`) | `±0.01` | `min - 0.01`, `min`, `min + 0.01`, `max - 0.01`, `max`, `max + 0.01` (nếu ngưỡng là hằng nhiều chữ số như `0.03928`, lấy cận biên 2 chữ số ngay hai phía `0.03` và `0.04`) |
| **Chuỗi (`str`)** | Chuỗi UTF-8 trong dấu nháy (`""`, `"a"`, `"abc"`) | `±1` ký tự (hoặc `±1` từ) | Độ dài `0`, `1`, `min - 1`, `min`, `min + 1`, `max - 1`, `max`, `max + 1` |
| **Danh sách / Tập hợp / Từ điển (`list`, `set`, `dict`)** | Tập phần tử gọn (`[]`, `[x]`, `{}`) | `±1` phần tử | Số phần tử `0`, `1`, `2`, `max - 1`, `max`, `max + 1` (vòng lặp trên tập đầu vào kiểm tra đủ `0`, `1`, `2`, `n - 1`, `n`, `n + 1` nếu có giới hạn `n`) |
| **Ngày (`date`)** | `YYYY-MM-DD` (ví dụ `2026-06-10`) | `±1 ngày` | `mốc - 1 ngày`, `mốc`, `mốc + 1 ngày` (và biên chuyển năm `31/12 → 01/01` nếu có) |
| **Ngày giờ (`datetime`)** | `YYYY-MM-DD HH:MM:SS` có múi giờ (`UTC`, cố định bằng `@freeze_time`) | `±1 giây` | `mốc - 1 giây`, `mốc`, `mốc + 1 giây` |
| **Đúng/Sai (`bool`) & `Enum` / lựa chọn rời rạc** | `True`/`False` hoặc hằng `Enum` chuẩn | Không áp dụng | Không có biên số – chỉ phân hoạch |
| **Đối tượng / Bản ghi (`Model` / `None`)** | Bản ghi hợp lệ, thiếu trường tùy chọn, hoặc `None` | `±1` bản ghi (nếu có giới hạn số lượng) | `0`, `1`, `max - 1`, `max`, `max + 1` bản ghi liên quan |
- **Xử lý trường hợp nghi ngờ mã nguồn có lỗi (`[NGHI LỖI]`)**:
  - Nếu theo đặc tả và lẽ thường hợp lý, một đầu vào phải cho ra kết quả rõ ràng, nhưng khi kiểm tra thấy mã nguồn có thể xử lý sai hoặc văng lỗi bất thường:
    - Trong bảng test case: **giữ nguyên Expected Output (EO) đúng theo đặc tả** và ghi thêm `[NGHI LỖI: <lý do ngắn>]`.
    - Trong code `pytest`: **giữ nguyên câu lệnh kiểm tra (`assert`) đúng theo bảng** và gắn nhãn `@pytest.mark.xfail(strict=True, reason="...")` (đánh dấu test này dự kiến thất bại do lỗi của mã nguồn).
    - **Không** sửa Expected Output (EO) cho khớp với lỗi của mã nguồn.

---

# 3. ĐẦU VÀO

## 3.1. Thông tin & Đặc tả unit
- Mã unit: `V2-001`
- Tên unit: `copy_event_data`
- Lô phân hệ: `V(G) 5+`
- Tệp nguồn: `src/pretalx/event/domain/event.py`
- File test đích: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_001_copy_event_data.py, kiemthu_tests/Unit_v2/bo_test_bien/test_V2_001_copy_event_data.py`

```markdown
### U002 `copy_event_data`
`event/domain/event.py:153-336` · hàm · CC 33

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | sự kiện đích; có / chưa có phòng |
| `source` | tham số | `Event` | sự kiện nguồn với cấu hình và dữ liệu |
| `skip_attributes` | tham số | tập tên thuộc tính hoặc `None` | — |
| `teams` | tham số | iterable `Team` | rỗng; có (giới hạn track có / không trong nguồn) |
| dữ liệu nguồn | DB | — | liên kết, mẫu thư (tự tạo / không), loại bài (có loại mặc định), track, tag, phòng (hiển thị / ẩn) và lịch rảnh, câu hỏi và lựa chọn, thông tin diễn giả, giai đoạn review (có / không có ngày), hạng mục điểm, cài đặt (giá trị `file://` / khác), tùy chọn người dùng, CfP |

**Output** (sự kiện đích được ghi đè)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | 14 thuộc tính cấu hình (ngôn ngữ, màu, múi giờ, email, plugin, cờ tính năng, các nhóm cài đặt, văn bản trang chủ / nổi bật) được chép, trừ thuộc tính trong `skip_attributes` |
| Luôn luôn | Chép liên kết bổ sung, track, tag, câu hỏi (kèm lựa chọn, track, loại bài theo bản mới), thông tin diễn giả, tùy chọn người dùng |
| Luôn luôn | Mẫu thư của đích bị xóa; chép mẫu thư không tự tạo của nguồn |
| Luôn luôn | Loại bài của đích (trừ loại mặc định) bị xóa; chép loại bài của nguồn; loại mặc định của nguồn thành mặc định của đích, loại mặc định cũ bị xóa |
| Có `teams` | Mỗi nhóm được thêm sự kiện đích; giới hạn track được ánh xạ sang track mới (track không ánh xạ được bị bỏ) |
| Đích chưa có phòng | Chép các phòng hiển thị của nguồn và lịch rảnh, dời theo độ lệch ngày bắt đầu |
| Luôn luôn | Giai đoạn review của đích bị xóa; chép từ nguồn, ở trạng thái không kích hoạt, ngày (nếu có) dời theo độ lệch |
| Luôn luôn | Hạng mục điểm của đích bị xóa; chép từ nguồn kèm điểm và track |
| Luôn luôn | Chép cài đặt trừ giá trị `file://`; chép dữ liệu CfP (trừ `skip_attributes`) |
| Luôn luôn | Gửi tín hiệu sao chép sự kiện kèm các bảng ánh xạ; khởi tạo phần còn thiếu của sự kiện đích |
| Câu hỏi / thông tin tham chiếu track hoặc loại không được chép | `KeyError` |

```

## 3.2. Cách gọi unit và công cụ dựng dữ liệu sẵn có
- Đường dẫn import: `pretalx.event.domain.event`
- Chữ ký gọi: `def copy_event_data(event, source, skip_attributes=None, teams=())`
- Decorator: `scopes_disabled()`
- Lưu ý môi trường & dữ liệu: Thời gian hiện tại (cố định bằng @freeze_time); Cấu hình / cờ tính năng của sự kiện; Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.event.domain.event import copy_event_data; copy_event_data(...)`
- Số lời gọi cần thay bằng stub: `2` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): event_copy_data.send | hàm/lớp/biến cùng module (thay bằng stub): initialise_event | gọi trên tham số đầu vào (driver truyền đối tượng giả): event.save, source.extra_links.all, event.mail_templates.all().delete, source.mail_templates.filter, event.submission_types.exclude(pk=event.cfp.default_type_id…, source.submission_types.all, … (+19)

- Công cụ tạo dữ liệu mẫu sẵn có trong dự án:
  - Các hàm tạo dữ liệu mẫu (`factory`) trong `tests.factories` (`EventFactory`, `SubmissionFactory`, `SubmissionTypeFactory`, `TrackFactory`, `SubmitterAccessCodeFactory`, `SpeakerFactory`, `QuestionFactory`, `ReviewFactory`, `RoomFactory`, `ScheduleFactory`, `TalkSlotFactory`, `UserFactory`, ...).
  - Các hàm phụ trợ trong `tests.utils` (`make_request`, `make_view`, `make_orga_user`, ...).
  - Hàm `@freeze_time("YYYY-MM-DD HH:MM:SS")` từ thư viện `freezegun` để cố định thời gian hiện tại khi test các mốc hạn chót.
  - Nếu test tạo hoặc đọc dữ liệu từ cơ sở dữ liệu Django, gắn nhãn `@pytest.mark.django_db` lên hàm test.

---

# 4. YÊU CẦU ĐỐI VỚI BỘ TEST

1. **Chỉ kiểm thử biến truyền vào**: bảng phân hoạch và bộ test biên chỉ liệt kê các biến đầu vào truyền vào hàm/phương thức (tham số và thuộc tính `self`/request đầu vào), không đưa biến cục bộ khai báo bên trong hàm vào bảng phân hoạch.
2. **Phủ đủ mọi lớp & đúng định dạng kiểu dữ liệu**: mọi lớp hợp lệ và không hợp lệ trong bảng phân hoạch đều phải xuất hiện ít nhất 1 lần; mọi giá trị biên/cận biên phải tuân thủ đúng định dạng và bước nhảy ở bảng mục 2 (`int`: `±1`, `float`: 2 chữ số sau dấu phẩy và bước `±0.01`, `date`: `±1 ngày`, `datetime`: `±1 giây`, chuỗi/danh sách: `±1` phần tử/ký tự).
3. **Đủ bộ Biên & Cận biên**: với mỗi biến đầu vào có ranh giới số lượng, độ dài, số thực hoặc thời gian, phải có đủ cả test case `Biên` và `Cận biên` (đưa chung vào `bo_test_bien/`).
3. **Đặt mã và thứ tự thống nhất**:
   - Đánh mã tuần tự: `V2-001-BB-01`, `V2-001-BB-02`, ...
   - Thứ tự dòng trong bảng: nhóm `Phân hoạch` trước, rồi tới `Biên`, cuối cùng là `Cận biên`.
4. **Khớp 1–1 giữa bảng và code `pytest`**:
   - Mỗi dòng trong bảng test case phải tương ứng với **đúng 1 lượt chạy test**.
   - Nếu viết từng hàm riêng: đặt tên `def test_V2-001_BB_01():`.
   - Nếu dùng tham số hóa (`@pytest.mark.parametrize`): truyền `ids=["V2-001-BB-01", ...]` để tên mỗi lượt chạy hiển thị đúng mã test case.
5. **Độc lập với bộ test gốc**: không đọc, không sao chép, không gọi bất kỳ hàm test nào từ `src/tests/` (chỉ được dùng các hàm tạo dữ liệu ở mục 3.2).

---

# 5. CÁC BƯỚC THỰC HIỆN

1. Đọc bảng Input trong đặc tả để liệt kê đủ các biến đầu vào (gồm cả dữ liệu từ cơ sở dữ liệu, cấu hình, thời gian/ngôn ngữ).
2. Với từng biến, chia lớp hợp lệ, lớp không hợp lệ (nếu có) và xác định các giá trị biên / cận biên.
3. Ghép thành danh sách test case theo thứ tự: Phân hoạch → Biên → Cận biên; ghi rõ `Precondition`, `Input` và `Expected Output (EO)`.
4. Viết file test `pytest` hoàn chỉnh, kiểm tra từng mã `V2-001-BB-nn` khớp với bảng và mỗi test chạy độc lập được với nhau.

---

# 6. KẾT QUẢ CẦN TRẢ VỀ

**A. Bảng Phân hoạch - Biên**

| Unit | File nguồn | Biến đầu vào | Lớp hợp lệ | Lớp không hợp lệ | Giá trị biên / cận biên chọn |
|---|---|---|---|---|---|
| `copy_event_data` | `src/pretalx/event/domain/event.py` | `<Tên biến>` | `P1: ...; P2: ...` | `<... hoặc ->` | `<... hoặc không có biên số – chỉ phân hoạch>` |

**B. Bảng Test case**

| Test Case ID | Unit | Source File | Technique | Partition / Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|---|---|
| `V2-001-BB-01` | `copy_event_data` | `src/pretalx/event/domain/event.py` | `Phân hoạch` / `Biên` / `Cận biên` | `<biến: P1; ...>` | `<dữ liệu cần dựng>` | `<tham số gọi>` | `<kết quả hoặc lỗi>` | *(điền sau khi chạy)* | *(Pass / XFAIL / Fail)* |

**C. File test Pytest**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_001_copy_event_data.py, kiemthu_tests/Unit_v2/bo_test_bien/test_V2_001_copy_event_data.py`.

---

# 7. LƯU Ý

- Không sửa mã nguồn `src/pretalx/`.
- Tuân thủ ràng buộc dữ liệu của bảng trong cơ sở dữ liệu (ví dụ: không gán `None` cho cột bắt buộc phải có giá trị).
- Khi kiểm tra ngày giờ có múi giờ, dùng mốc năm hiện đại hợp lệ và cố định bằng `@freeze_time(...)`.
- Không viết thêm giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
