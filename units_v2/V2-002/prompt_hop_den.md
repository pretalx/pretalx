# 1. NHIỆM VỤ

Bạn là kỹ sư kiểm thử phần mềm (Software Test Engineer). Dựa **duy nhất vào đặc tả hành vi** của unit ở mục 3, hãy thực hiện kiểm thử hộp đen theo phương pháp **Kết hợp Phân hoạch tương đương yếu (Weak Robust ECT) + Kiểm thử Giá trị biên mạnh (Robust BVA)**:

1. Lập **Bảng 1 — Bảng Xác định Biến đầu vào, Giá trị `Norm`, Bước nhảy `ε`, Phân vùng tương đương & Biên mạnh (`{B - ε, B, B + ε}`)**.
2. Thiết kế tách biệt 2 bộ test hộp đen (nhưng dùng chung 1 tập `Norm` nền theo nguyên tắc One-Factor-at-a-Time):
   - **Bộ test Phân hoạch yếu (`bo_test_phan_hoach`)**: kèm Bảng Phân hoạch ở đầu file + phần mô tả *"Kiểm thử biến gì, như thế nào"*.
   - **Bộ test Biên & Cận biên mạnh (`bo_test_bien`)** (chỉ tạo khi có ít nhất 1 biến đầu vào có biên số/độ dài/ngày-giờ/vòng lặp): kèm **Bảng Xác định Biến xét biên, `Norm`, Bước `ε` & Biên mạnh** ở đầu file + phần mô tả *"Kiểm thử biến gì, như thế nào"*.
3. Đánh mã tuần tự `V2-002-BB-01`, `V2-002-BB-02`, ... và viết **mã nguồn kiểm thử bằng `pytest`** chạy độc lập trên dự án **pretalx**.

- **Nguyên tắc hộp đen tuyệt đối**: Không nhìn cấu trúc `if`/`else`/`for` bên trong mã nguồn để thiết kế test hay suy ra `Expected Output (EO)`. Mọi `EO` phải được tính tay từ đặc tả; nếu mã nguồn thật chạy khác `EO`, giữ nguyên `EO` theo đặc tả và đánh dấu `[NGHI LỖI]`.

---

# 2. KHÁI NIỆM & QUY ĐỊNH BẮT BUỘC

## 2.1. Phạm vi biến được kiểm thử (áp dụng cho cả Phân hoạch và Biên)
- **Chỉ kiểm thử các biến đầu vào truyền vào hàm/phương thức**: các tham số trong chữ ký `def ...(...)`, hoặc thuộc tính đầu vào gắn sẵn trên `self` / `request` / dữ liệu DB nền được truyền vào theo đặc tả.
- **Không** đưa các **biến cục bộ khai báo hoặc tính toán bên trong thân hàm** (như `delta`, `diff`, `count`, `deadline` cục bộ...) làm biến phân hoạch/biên riêng. Nếu đặc tả có điều kiện phụ thuộc vào hiệu/tổng hai biến đầu vào, hãy biểu diễn và chọn giá trị trực tiếp trên các **biến đầu vào truyền vào**.
- **Mỗi file test (cả `.md` lẫn docstring đầu file `.py`) bắt buộc nêu rõ**: đang kiểm thử **những biến đầu vào nào**, biến nào bị loại (biến cục bộ), giá trị **`Norm`** của từng biến là gì, và cách kết hợp test case ra sao.

## 2.2. Quy tắc tìm giá trị chuẩn `Norm` (Nominal Value)
- Với **mỗi biến đầu vào**, phải xác định đúng **1 giá trị `Norm`** nằm an toàn **ở giữa miền hợp lệ** (tuyệt đối tránh nằm tại biên hoặc sát biên), dùng làm giá trị nền cho mọi biến **không** đang được kiểm tra:
  - **Miền đóng `[min, max]`**: lấy trung điểm `(min + max) / 2` (làm tròn theo đúng định dạng của kiểu dữ liệu: `int` làm tròn nguyên, `float`/`Decimal` làm tròn 2 chữ số thập phân).
  - **Miền mở 1 phía (ví dụ `x ≥ 1` hoặc độ dài chuỗi/danh sách không giới hạn trên)**: chọn 1 giá trị đại diện an toàn, đủ xa biên (ví dụ `5` cho số nguyên/độ dài, `"normal_title"` cho chuỗi, `3` phần tử cho danh sách), ghi rõ lý do chọn.
  - **Ngày (`date`) / Ngày giờ (`datetime`)**: chọn 1 mốc an toàn nằm giữa khoảng hợp lệ (ví dụ cách hạn chót ít nhất vài ngày/giờ).
  - **Kiểu `bool`, `Enum`, đối tượng (`Model`)**: chọn trạng thái mặc định hoặc trạng thái hợp lệ phổ biến nhất trong đặc tả làm `Norm`.

## 2.3. Quy tắc Phân hoạch tương đương yếu (Weak Robust ECT) & Chọn giá trị đại diện
- **Chia vùng (Partition)**:
  - Chia miền giá trị của từng biến đầu vào thành các **vùng hợp lệ (Valid Partition)** và **vùng không hợp lệ (Invalid Partition)** đúng theo các mốc có sẵn trong đặc tả (**không tự bịa thêm mốc**).
  - Các vùng **ngoài `min`/`max`** (nhỏ hơn giá trị nhỏ nhất cho phép, lớn hơn giá trị lớn nhất cho phép, `None`, chuỗi rỗng hoặc sai kiểu nếu đặc tả có quy định) đều phải được tách thành **vùng không hợp lệ riêng**.
  - Đánh ký hiệu từng vùng là `P1, P2, ...` (hợp lệ) và `I1, I2, ...` (hoặc `P3, ...` ghi rõ cột Invalid) để đối chiếu 1–1 với bảng test case.
- **Cách chọn giá trị đại diện (chọn ngẫu nhiên có kiểm soát ở giữa vùng)**:
  - Trong **mỗi vùng**, chỉ chọn đúng **1 giá trị đại diện nằm Ở GIỮA vùng** (chọn ngẫu nhiên có kiểm soát trong khoảng mở `(a, b)` của vùng, **cố tình tránh các điểm biên** — vì ranh giới đã do bộ Biên mạnh đảm nhiệm).
  - Với vùng rời rạc (`bool`, `Enum`), chọn đúng giá trị của phần tử trong vùng đó.
- **Nguyên tắc tổ hợp Phân hoạch yếu (Weak Normal + Weak Robust)**:
  - **Baseline**: có ít nhất 1 test case **All-Norm** (mọi biến đều ở giá trị `Norm`) hoặc ghép trực tiếp vào tổ hợp hợp lệ đầu tiên.
  - **Phủ vùng hợp lệ (Weak Normal)**: mỗi vùng hợp lệ của mỗi biến phải xuất hiện **ít nhất 1 lần** (có thể ghép song song các vùng hợp lệ của nhiều biến để giảm số test, hoặc giữ các biến còn lại ở `Norm`).
  - **Phủ vùng không hợp lệ (Weak Robust — Single-Fault / OFAT)**: **mỗi test case chỉ đặt ĐÚNG 1 biến vào 1 vùng không hợp lệ**, tất cả các biến đầu vào còn lại giữ nguyên giá trị **`Norm`** (để lỗi của biến này không che khuất lỗi của biến kia).

## 2.4. Quy tắc Kiểm thử Giá trị biên mạnh (Robust BVA) & Bước nhảy `ε`
- **Biên mạnh (Robust BVA)**: với **mỗi mốc biên `B`** có trong đặc tả (không tự bịa mốc), lấy đủ **3 điểm**:
  - **Cận biên dưới**: `B - ε`
  - **Đúng biên**: `B`
  - **Cận biên trên**: `B + ε`
  *(Nếu 1 biến có khoảng hợp lệ `[min, max]`, đủ 6 điểm `{min - ε, min, min + ε, max - ε, max, max + ε}` kết hợp `Norm` → công thức kinh điển `6n + 1` cho `n` biến có biên.)*
- **Xử lý điểm bất khả thi & khử trùng lặp**:
  - Nếu cận biên `B - ε` bất khả thi về cấu trúc dữ liệu (ví dụ `len(list) = -1` khi biên `B = 0`), **không bịa giá trị vô nghĩa** mà ghi chú rõ trong bảng: *"B - 1 = -1 bất khả thi với độ dài tập hợp (chỉ xét B = 0, B + 1 = 1)"*.
  - Nếu biên là `B = 1` với độ dài/số lượng phần tử, **bắt buộc xét đủ 3 điểm `{0, 1, 2}`** (trừ khi DB/ORM cấm tuyệt đối `0` thì ghi rõ lý do trong `Precondition`/bảng biên).
  - Nếu hai mốc biên sát nhau làm trùng điểm (ví dụ `B1 = 0, B2 = 1`), khử trùng để mỗi điểm chỉ xuất hiện 1 lần.
- **Nguyên tắc One-Factor-at-a-Time (OFAT) khi kết hợp Biên mạnh + Phân hoạch yếu**:
  - Trong **mỗi test case của Bộ test Biên & Cận biên**, chỉ đặt **ĐÚNG 1 biến đầu vào** vào 1 điểm trong tập `{B - ε, B, B + ε}`; **tất cả các biến đầu vào còn lại giữ đúng giá trị `Norm`** của chúng.
  - Ngoại lệ duy nhất: nếu đặc tả có **ràng buộc liên biến** (ví dụ `start < end`, hoặc biến B chỉ được kiểm tra khi biến A ở 1 trạng thái kích hoạt cụ thể), phải ghi rõ điều kiện nền này vào cột `Precondition`.
- **Quy định định dạng kiểu dữ liệu và bước nhảy `ε`**:

| Kiểu dữ liệu | Định dạng chuẩn | Bước nhảy `ε` | Quy tắc chọn `Norm` | Bộ Biên mạnh `{B - ε, B, B + ε}` |
|---|---|---|---|---|
| **Số nguyên (`int`)** | Số nguyên không phần thập phân (`-1`, `0`, `1`, `10`) | `ε = 1` | Trung điểm `(min+max)/2` hoặc số tiêu biểu xa biên (vd `5`) | `min - 1`, `min`, `min + 1`, `max - 1`, `max`, `max + 1` |
| **Số thực (`float` / `Decimal`)** | **2 chữ số sau dấu phẩy** (`0.00`, `2.25`, `1.00`) | `ε = 0.01` | Trung điểm làm tròn 2 chữ số (vd `0.50`) | `B - 0.01`, `B`, `B + 0.01` (nếu hằng có nhiều chữ số như `0.03928`, lấy 2 cận biên 2 chữ số sát nhất `0.03` và `0.04`) |
| **Chuỗi (`str`)** | Chuỗi UTF-8 trong dấu nháy (`""`, `"a"`, `"abc"`) | `ε = 1` ký tự (hoặc `1` từ) | Chuỗi độ dài an toàn ở giữa miền (vd `"sample_text"`) | Độ dài `B - 1`, `B`, `B + 1` (bỏ `-1` nếu `B = 0`) |
| **Danh sách / Tập hợp / Từ điển (`list`, `set`, `dict`)** | Tập phần tử gọn (`[]`, `[x]`, `{}`) | `ε = 1` phần tử | Tập có số phần tử ở giữa miền (vd `3` phần tử) | Số phần tử `B - 1`, `B`, `B + 1` (vòng lặp giới hạn `n`: `0, 1, 2, n-1, n, n+1`) |
| **Ngày (`date`)** | `YYYY-MM-DD` (vd `2026-06-10`) | `ε = 1 ngày` | Ngày nằm giữa khoảng hợp lệ | `B - 1 ngày`, `B`, `B + 1 ngày` |
| **Ngày giờ (`datetime`)** | `YYYY-MM-DD HH:MM:SS` (`UTC`, cố định bằng `@freeze_time`) | `ε = 1 giây` | Mốc giờ cách xa biên (vd trước hạn chót 1 ngày) | `B - 1 giây`, `B`, `B + 1 giây` |
| **Đúng/Sai (`bool`) & `Enum`** | `True`/`False` hoặc hằng `Enum` | Không áp dụng | Trạng thái mặc định / phổ biến nhất | Không có biên số – chỉ phân hoạch |
| **Đối tượng / Bản ghi (`Model` / `None`)** | Bản ghi hợp lệ hoặc `None` | `ε = 1` bản ghi (nếu đếm số lượng) | 1 bản ghi hợp lệ đầy đủ | `B - 1`, `B`, `B + 1` bản ghi (nếu đặc tả xét ngưỡng số lượng) |

## 2.5. Xử lý nghi ngờ mã nguồn có lỗi (`[NGHI LỖI]`)
- **Không sửa mã nguồn `src/pretalx/`** (không cấy lỗi vào mã nguồn gốc pretalx).
- Nếu thực thi cho `Actual Output` khác với `Expected Output (EO)` suy từ đặc tả:
  - Giữ nguyên `EO` theo đặc tả, ghi rõ `Actual Output` thực tế và chú thích `[NGHI LỖI: <lý do ngắn>]`.
  - Trong `pytest`: giữ nguyên `assert` theo `EO` và gắn `@pytest.mark.xfail(strict=True, reason="NGHI LỖI: ...")`.

---

# 3. ĐẦU VÀO

## 3.1. Thông tin & Đặc tả unit
- Mã unit: `V2-002`
- Tên unit: `SubmissionOrgaForm.__init__`
- Lô phân hệ: `V(G) 5+`
- Tệp nguồn: `src/pretalx/submission/interfaces/forms/submission.py`
- File test đích: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_002_SubmissionOrgaForm___init.py, kiemthu_tests/Unit_v2/bo_test_bien/test_V2_002_SubmissionOrgaForm___init.py`

```markdown
### U003 `SubmissionOrgaForm.__init__`
`submission/interfaces/forms/submission.py:320-417` · phương thức · CC 30

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | có / không có tag; có / không có track hoạt động; 1 / nhiều ngôn ngữ nội dung; tính năng `present_multiple_times` bật / tắt |
| `anonymise` | tham số | bool | False; True |
| `instance` | kwargs | `Submission` hoặc `None` | mới; đã lưu (trạng thái được chấp nhận / khác; có / không có slot trong lịch nháp); dữ liệu ẩn danh có / không |
| `initial` | kwargs | dict hoặc `None` | — |
| loại bài của sự kiện | DB | — | 1; nhiều |

**Output**: form bài phía ban tổ chức

| Điều kiện | Kết quả |
|---|---|
| Bài đã lưu có slot trong lịch nháp | Giá trị đầu `room`, `start`, `end` lấy từ slot sớm nhất |
| `anonymise` | Giá trị đầu mỗi trường: giá trị ẩn danh nếu khác rỗng, không thì giá trị gốc, không thì `""`; form gắn với bài trống mới |
| Bài mới, không `anonymise` | Có trường `state` (bỏ lựa chọn `DRAFT`, mặc định `SUBMITTED`) |
| Còn lại | Không có trường `state` |
| Bài mới (gồm cả chế độ `anonymise`) hoặc ở trạng thái được chấp nhận | Thêm trường `room` (phòng hiển thị), `start`, `end` (không bắt buộc) |
| Sự kiện không có tag | Không có trường `tags`; có tag thì `tags` không bắt buộc, chỉ tag của sự kiện |
| Tính năng `present_multiple_times` tắt | Không có `slot_count` |
| Không có track hoạt động | Không có `track`; có thì chỉ track của sự kiện |
| 1 ngôn ngữ nội dung | Không có `content_locale`; nhiều thì lựa chọn là ngôn ngữ nội dung |
| Thời lượng không bắt buộc và > 1 loại bài | Thêm gợi ý thời lượng mặc định |
| Luôn luôn | Loại bài chỉ của sự kiện; tóm tắt 2 dòng; cấu hình trường đăng ký khán giả (U067) |

**Tùy chọn**

- `anonymise=True` mà không có `instance` gây lỗi thuộc tính.
- Giá trị ẩn danh rỗng / `False` / `0` bị coi như không có.

```

## 3.2. Cách gọi unit và công cụ dựng dữ liệu sẵn có
- Đường dẫn import: `pretalx.submission.interfaces.forms.submission`
- Chữ ký gọi: `def __init__(self, event, anonymise=False, **kwargs)`
- Tạo/truyền đối tượng lớp `SubmissionOrgaForm`
  - Hàm khởi tạo: `def __init__(self, event, anonymise=False, **kwargs)`
- Lưu ý môi trường & dữ liệu: Cấu hình / cờ tính năng của sự kiện; Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.submission.interfaces.forms.submission import SubmissionOrgaForm; SubmissionOrgaForm.__init__(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `3` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): DateTimeField, TalkSlot._meta.get_field | phương thức lớp cha qua super() (thay bằng stub): super().__init__ | phương thức/thuộc tính của self/cls (đối tượng giả): self._configure_attendee_signup_required, self.event.submission_types.all, self.event.tags.exists, self.fields.pop, self.event.tags.all | gọi trên tham số đầu vào (driver truyền đối tượng giả): kwargs.get, kwargs['initial'].update, kwargs.pop, event.get_feature_flag, event.tracks.all, event.rooms.visible

- Công cụ tạo dữ liệu mẫu sẵn có: `SimpleNamespace`, `MagicMock`, `monkeypatch`, `RequestFactory`, `tests.factories`, `tests.utils`, `@freeze_time(...)`.
- Nếu test tạo hoặc đọc dữ liệu từ cơ sở dữ liệu Django, gắn `@pytest.mark.django_db`.

---

# 4. YÊU CẦU ĐỐI VỚI BỘ TEST

1. **Chỉ kiểm thử biến truyền vào**: không đưa biến cục bộ vào bảng phân hoạch hay bảng biên.
2. **Mỗi file test đều có phần mô tả "Kiểm thử biến gì, như thế nào"**: nêu rõ danh sách biến đầu vào, `Norm`, bước `ε`, cách chọn đại diện ở giữa vùng, và nguyên tắc kết hợp Phân hoạch yếu + Biên mạnh (OFAT).
3. **Đủ 2 bảng cấu trúc rõ ràng**:
   - File `bo_test_phan_hoach.md/.csv`: Mục 1 = **Bảng Phân hoạch & `Norm`** → Mục 2 = **Bảng Test Case Phân hoạch yếu**.
   - File `bo_test_bien.md/.csv`: Mục 1 = **Bảng Xác định Biến xét biên, `Norm`, Bước `ε` & Biên mạnh (`{B-ε, B, B+ε}`)** (nêu rõ cả các biến không xét biên) → Mục 2 = **Bảng Test Case Biên & Cận biên (OFAT)**.
4. **Đặt mã và khớp 1–1 giữa bảng và code `pytest`**:
   - Đánh mã tuần tự: `V2-002-BB-01`, `V2-002-BB-02`, ... (nhóm Phân hoạch trước, sau đó đến Biên & Cận biên).
   - Mỗi dòng trong bảng ứng với đúng 1 lượt chạy test (`def test_V2-002_BB_01()` hoặc `@pytest.mark.parametrize(..., ids=["V2-002-BB-01", ...])`).
5. **Độc lập với bộ test gốc**: không đọc, không sao chép, không gọi hàm test nào từ `src/tests/`. Không dùng dấu `...` thay cho code hoặc dữ liệu cần điền đầy đủ.

---

# 5. CÁC BƯỚC THỰC HIỆN

1. Đọc bảng Input trong đặc tả để liệt kê đủ các **biến đầu vào truyền vào**.
2. Với từng biến, xác định: Kiểu dữ liệu & bước `ε`, giá trị **`Norm`**, các **Vùng hợp lệ / Không hợp lệ** kèm **giá trị đại diện ở giữa vùng**, và các điểm **Biên mạnh `{B - ε, B, B + ε}`** (nếu có biên; nếu không thì ghi rõ lý do).
3. Sinh **Bộ test Phân hoạch yếu** (mỗi vùng hợp lệ ≥ 1 lần; mỗi vùng không hợp lệ 1 TC riêng với biến khác = `Norm`).
4. Sinh **Bộ test Biên mạnh** (OFAT: mỗi TC đặt 1 biến tại 1 điểm `{B - ε, B, B + ε}`, các biến còn lại = `Norm`).
5. Tính tay `Expected Output (EO)` từ đặc tả, viết code `pytest` hoàn chỉnh, chạy thật để ghi `Actual Output` và `Result` (`Pass` / `XFAIL` / `Fail`).

---

# 6. KẾT QUẢ CẦN TRẢ VỀ

**A. Bảng Phân tích Biến đầu vào (`Norm` – Bước `ε` – Phân hoạch – Biên mạnh)**

| Input Variable | Type & Step (`ε`) | Norm | Valid Partitions (Representative Value) | Invalid Partitions (Representative Value) | Robust Boundaries `{B - ε, B, B + ε}` |
|---|---|---|---|---|---|
| `<Tên biến>` | `<int, ε=1>` | `<giá trị Norm>` | `P1: ... (đại diện: ...)` | `I1: ... (đại diện: ...)` hoặc `—` | `<B-ε, B, B+ε>` hoặc `Không có biên số – chỉ phân hoạch` |

**B. Bảng Test Case Phân hoạch yếu (`bo_test_phan_hoach`)**

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| `V2-002-BB-01` | `<biến: P1; các biến khác: Norm>` | `<dữ liệu nền>` | `<tham số gọi>` | `<kết quả theo đặc tả>` | *(điền sau khi chạy)* | *(Pass / XFAIL / Fail)* |

**C. Bảng Test Case Biên & Cận biên mạnh (`bo_test_bien`, áp dụng OFAT với `Norm`)**

| Test Case ID | Variable Under Test | Technique | Boundary (`B ± ε`) | Precondition (Other Vars = Norm) | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|---|
| `V2-002-BB-xx` | `<tên biến>` | `Biên` / `Cận biên` | `<B - ε / B / B + ε>` | `<biến khác = Norm>` | `<tham số gọi>` | `<kết quả theo đặc tả>` | *(điền sau khi chạy)* | *(Pass / XFAIL / Fail)* |

**D. File test Pytest**: đầy đủ docstring đầu file mô tả *"Kiểm thử biến gì, như thế nào (`Norm`, `ε`, Phân hoạch yếu + Biên mạnh OFAT)"*, mã Python hoàn chỉnh không dùng `...`.

---

# 7. LƯU Ý

- Không sửa mã nguồn `src/pretalx/`.
- Tuân thủ ràng buộc dữ liệu của DB khi dùng `@pytest.mark.django_db`.
- Cố định thời gian bằng `@freeze_time("YYYY-MM-DD HH:MM:SS")` khi kiểm thử mốc ngày/giờ.
