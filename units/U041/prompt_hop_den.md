# 1. NHIỆM VỤ

Bạn là kỹ sư kiểm thử phần mềm. Dựa vào **đặc tả hành vi** của unit ở mục 3, hãy:
1. Lập **bảng phân hoạch tương đương và giá trị biên**.
2. Thiết kế **bảng test case hộp đen** đánh mã `U041-BB-01`, `U041-BB-02`, ...
3. Viết **mã nguồn kiểm thử bằng `pytest`** (công cụ chạy test tự động của Python) chạy được trên dự án **pretalx**.

- Không dùng cấu trúc `if`/`else`/`for` bên trong hàm để thiết kế test. Mọi test case phải xuất phát từ đầu vào, miền giá trị và kết quả mong đợi trong đặc tả.

---

# 2. KHÁI NIỆM

- **Phân hoạch tương đương (kiểu phân hoạch yếu)**:
  - Chia miền giá trị của **từng biến đầu vào** thành các nhóm (gọi là **lớp**): lớp **hợp lệ** (hàm chấp nhận và xử lý được) và lớp **không hợp lệ** (hàm báo lỗi, từ chối hoặc ngoài phạm vi cho phép).
  - Trong cùng một lớp, các giá trị được coi là cho cách xử lý giống nhau nên chỉ cần chọn một giá trị đại diện.
  - Đánh ký hiệu từng lớp là `P1, P2, ...` cho mỗi biến để đối chiếu với bảng test case.
  - Với **phân hoạch yếu**: mỗi lớp hợp lệ chỉ cần xuất hiện trong **ít nhất một** test case (có thể ghép nhiều biến hợp lệ vào cùng một test case để tránh quá nhiều tổ hợp); mỗi lớp không hợp lệ hoặc tình huống báo lỗi nên kiểm tra riêng từng trường hợp để lỗi này không che mất lỗi kia.
- **Kiểm thử giá trị biên và cận biên**:
  - Lỗi thường nằm ở mép của miền giá trị (như `0`, `1`, rỗng, đúng bằng hạn chót, giá trị nhỏ nhất/lớn nhất).
  - **Biên**: giá trị nằm đúng trên ranh giới (ví dụ: đúng bằng hạn chót `deadline`, số lượng bằng `0`, `1`, `min`, `max`).
  - **Cận biên**: giá trị nằm ngay sát hai bên ranh giới (ví dụ: `deadline - 1 giây`, `deadline + 1 giây`, `min - 1`, `max + 1`).
  - Nếu đầu vào chỉ là giá trị Đúng/Sai hoặc danh sách lựa chọn rời rạc không có thứ tự số lượng/thời gian thì ghi rõ *"không có biên số – chỉ phân hoạch"*.
- **Xử lý trường hợp nghi ngờ mã nguồn có lỗi (`[NGHI LỖI]`)**:
  - Nếu theo đặc tả và lẽ thường hợp lý, một đầu vào phải cho ra kết quả rõ ràng, nhưng khi kiểm tra thấy mã nguồn có thể xử lý sai hoặc văng lỗi bất thường:
    - Trong bảng test case: **giữ nguyên Kết quả mong đợi đúng theo đặc tả** và ghi thêm `[NGHI LỖI: <lý do ngắn>]`.
    - Trong code `pytest`: **giữ nguyên câu lệnh kiểm tra (`assert`) đúng theo bảng** và gắn nhãn `@pytest.mark.xfail(strict=True, reason="...")` (đánh dấu test này dự kiến thất bại do lỗi của mã nguồn).
    - **Không** sửa kết quả mong đợi cho khớp với lỗi của mã nguồn.

---

# 3. ĐẦU VÀO

## 3.1. Thông tin & Đặc tả unit
- Mã unit: `U041`
- Tên unit: `ProfilePictureField.clean`
- Lô phân hệ: `common_tables_forms`
- Tệp nguồn: `src/pretalx/common/forms/fields.py`
- File test đích: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U041_ProfilePictureField_clean.py, kiemthu_tests/Unit/bo_test_bien/test_U041_ProfilePictureField_clean.py, kiemthu_tests/Unit/bo_test_can_bien/test_U041_ProfilePictureField_clean.py`

```markdown
### U041 `ProfilePictureField.clean`
`common/forms/fields.py:291-350` · phương thức · CC 16

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | dict `{action, file}` hoặc khác | không phải dict; dict |
| `action` | tham số | str, mặc định `"keep"` | `keep`; `remove`; `select_<pk>`; `upload`; giá trị khác |
| `file` | tham số | file tải lên hoặc rỗng | rỗng; có |
| phần mở rộng, kiểu MIME của file | tham số | str | là ảnh JPG/PNG/GIF/WebP; không phải |
| kích thước file | tham số | int (byte) | ≤ 10 MB; > 10 MB |
| `self.required` | self | bool | True; False |
| `self.current_picture` | self | ảnh hiện tại hoặc rỗng | có; không |
| `self.upload_only` | self | bool | True; False |
| ảnh theo `<pk>` | DB | `ProfilePicture` | thuộc người dùng; không tồn tại hoặc của người khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `value` không phải dict | `None` |
| `keep`, bắt buộc và chưa có ảnh | `ValidationError` "Please provide a profile picture!" (`required`) |
| `keep`, trường hợp khác | `None` (giữ nguyên ảnh) |
| `remove`, bắt buộc | `ValidationError` "Please provide a profile picture!" |
| `remove`, không bắt buộc | `False` (xóa ảnh) |
| `select_<pk>` khi chỉ cho tải lên, hoặc `<pk>` không phải số, hoặc ảnh không thuộc người dùng | `ValidationError` "Invalid picture selection." |
| `select_<pk>` hợp lệ | Đối tượng ảnh đã chọn |
| `upload` không có file | `ValidationError` "No file was uploaded." |
| `upload`, phần mở rộng hoặc kiểu MIME không phải ảnh được phép | `ValidationError` "Please upload an image file (JPG, PNG, GIF, or WebP)." |
| `upload`, file lớn hơn 10 MB | `ValidationError` "Please do not upload files larger than 10 MB!" |
| `upload`, nội dung không phải ảnh hợp lệ | `ValidationError` |
| `upload` hợp lệ | Chính file đó |
| `action` khác các giá trị trên | `None` |

**Tùy chọn**
- Biên kích thước: đúng 10 MB hợp lệ; 10 MB + 1 byte lỗi.
```

## 3.2. Cách gọi unit và công cụ dựng dữ liệu sẵn có
- Đường dẫn import: `pretalx.common.forms.fields`
- Chữ ký gọi: `def clean(self, value, initial=None)`
- Tạo/truyền đối tượng lớp `ProfilePictureField`
  - Hàm khởi tạo: `def __init__(self, *args, user=None, current_picture=None, upload_only=False, **kwargs)`
- Lưu ý môi trường & dữ liệu: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)

- Công cụ tạo dữ liệu mẫu sẵn có trong dự án:
  - Các hàm tạo dữ liệu mẫu (`factory`) trong `tests.factories` (`EventFactory`, `SubmissionFactory`, `SubmissionTypeFactory`, `TrackFactory`, `SubmitterAccessCodeFactory`, `SpeakerFactory`, `QuestionFactory`, `ReviewFactory`, `RoomFactory`, `ScheduleFactory`, `TalkSlotFactory`, `UserFactory`, ...).
  - Các hàm phụ trợ trong `tests.utils` (`make_request`, `make_view`, `make_orga_user`, ...).
  - Hàm `@freeze_time("YYYY-MM-DD HH:MM:SS")` từ thư viện `freezegun` để cố định thời gian hiện tại khi test các mốc hạn chót.
  - Nếu test tạo hoặc đọc dữ liệu từ cơ sở dữ liệu Django, gắn nhãn `@pytest.mark.django_db` lên hàm test.

---

# 4. YÊU CẦU ĐỐI VỚI BỘ TEST

1. **Phủ đủ mọi lớp**: mọi lớp hợp lệ và không hợp lệ trong bảng phân hoạch đều phải xuất hiện ít nhất 1 lần trong bảng test case.
2. **Đủ bộ Biên & Cận biên**: với mỗi biến có ranh giới số lượng, độ dài hoặc thời gian, phải có đủ cả test case `Biên` và `Cận biên`.
3. **Đặt mã và thứ tự thống nhất**:
   - Đánh mã tuần tự: `U041-BB-01`, `U041-BB-02`, ...
   - Thứ tự dòng trong bảng: nhóm `Phân hoạch` trước, rồi tới `Biên`, cuối cùng là `Cận biên`.
4. **Khớp 1–1 giữa bảng và code `pytest`**:
   - Mỗi dòng trong bảng test case phải tương ứng với **đúng 1 lượt chạy test**.
   - Nếu viết từng hàm riêng: đặt tên `def test_U041_BB_01():`.
   - Nếu dùng tham số hóa (`@pytest.mark.parametrize`): truyền `ids=["U041-BB-01", ...]` để tên mỗi lượt chạy hiển thị đúng mã test case.
5. **Độc lập với bộ test gốc**: không đọc, không sao chép, không gọi bất kỳ hàm test nào từ `src/tests/` (chỉ được dùng các hàm tạo dữ liệu ở mục 3.2).

---

# 5. CÁC BƯỚC THỰC HIỆN

1. Đọc bảng Input trong đặc tả để liệt kê đủ các biến đầu vào (gồm cả dữ liệu từ cơ sở dữ liệu, cấu hình, thời gian/ngôn ngữ).
2. Với từng biến, chia lớp hợp lệ, lớp không hợp lệ (nếu có) và xác định các giá trị biên / cận biên.
3. Ghép thành danh sách test case theo thứ tự: Phân hoạch → Biên → Cận biên; ghi rõ tiền điều kiện, đầu vào và kết quả mong đợi.
4. Viết file test `pytest` hoàn chỉnh, kiểm tra từng mã `U041-BB-nn` khớp với bảng và mỗi test chạy độc lập được với nhau.

---

# 6. KẾT QUẢ CẦN TRẢ VỀ

**A. Bảng Phân hoạch - Biên**

| Unit | File nguồn | Biến đầu vào | Lớp hợp lệ | Lớp không hợp lệ | Giá trị biên / cận biên chọn |
|---|---|---|---|---|---|
| `ProfilePictureField.clean` | `src/pretalx/common/forms/fields.py` | `<Tên biến>` | `P1: ...; P2: ...` | `<... hoặc ->` | `<... hoặc không có biên số – chỉ phân hoạch>` |

**B. Bảng Test case**

| Mã TC | Unit | File nguồn | Kỹ thuật | Lớp / biên được phủ | Tiền điều kiện | Đầu vào | Kết quả mong đợi |
|---|---|---|---|---|---|---|---|
| `U041-BB-01` | `ProfilePictureField.clean` | `src/pretalx/common/forms/fields.py` | `Phân hoạch` / `Biên` / `Cận biên` | `<biến: P1; ...>` | `<dữ liệu cần dựng>` | `<tham số gọi>` | `<kết quả hoặc lỗi>` |

**C. File test Pytest**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_phan_hoach/test_U041_ProfilePictureField_clean.py, kiemthu_tests/Unit/bo_test_bien/test_U041_ProfilePictureField_clean.py, kiemthu_tests/Unit/bo_test_can_bien/test_U041_ProfilePictureField_clean.py`.

---

# 7. LƯU Ý

- Không sửa mã nguồn `src/pretalx/`.
- Tuân thủ ràng buộc dữ liệu của bảng trong cơ sở dữ liệu (ví dụ: không gán `None` cho cột bắt buộc phải có giá trị).
- Khi kiểm tra ngày giờ có múi giờ, dùng mốc năm hiện đại hợp lệ và cố định bằng `@freeze_time(...)`.
- Không viết thêm giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
