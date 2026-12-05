# 1. NHIỆM VỤ

Bạn là kỹ sư kiểm thử phần mềm. Hãy đọc mã nguồn của **một hàm hoặc phương thức Python** (gọi là **unit**) ở mục 3 và viết **bảng đặc tả hành vi** cho unit đó.

- Dự án: **pretalx** (hệ thống quản lý hội nghị viết bằng Python và Django).
- Dự án không có sẵn tài liệu mô tả chi tiết cho từng hàm. Bạn cần đọc mã nguồn để rút ra **unit làm gì** (với đầu vào nào thì cho ra kết quả nào), **không** kể lại từng câu lệnh bên trong.

---

# 2. KHÁI NIỆM VÀ QUY ƯỚC

- **Unit (đơn vị kiểm thử)**: một hàm riêng lẻ, một phương thức của lớp (`class`), một thuộc tính tự tính (`@property` / `@cached_property`), hoặc hàm khởi tạo đối tượng (`__init__`).
- **Input**: chỉ gồm các dữ liệu **truyền từ bên ngoài vào** unit để quyết định kết quả (tuyệt đối **không** đưa biến cục bộ khai báo hoặc tính toán bên trong thân hàm vào bảng Input). Các nguồn Input hợp lệ gồm:
  - `tham số`: giá trị truyền trực tiếp trong dấu ngoặc của hàm/phương thức.
  - `self`: thuộc tính trạng thái đầu vào đã có sẵn trên đối tượng trước khi gọi.
  - `DB` / `cấu hình` / `request` / `môi trường`: dữ liệu hệ thống gắn trực tiếp với đối tượng/yêu cầu truyền vào (ví dụ sự kiện, thời gian hiện tại, ngôn ngữ).
- **Kiểu dữ liệu & định dạng chuẩn trong bảng Input**: luôn ghi rõ kiểu cụ thể (`int`, `float` / `Decimal` 2 chữ số sau dấu phẩy, `str`, `bool`, `list`/`set`/`dict`, `date` dạng `YYYY-MM-DD`, `datetime` dạng `YYYY-MM-DD HH:MM:SS`, `Enum`, `Model` hoặc `None`).
- **Miền giá trị**: các nhóm giá trị mà unit xử lý khác nhau (ví dụ: không có giá trị `None`, chuỗi rỗng, nhỏ hơn 0, bằng 0, lớn hơn 0; hoặc trước hạn chót, đúng hạn chót, quá hạn chót). Đây là cơ sở để chia nhóm kiểm thử hộp đen ở bước sau.
- **Output**: mọi kết quả có thể xảy ra ứng với từng điều kiện của Input, gồm:
  - Giá trị hàm trả về.
  - Lỗi (ngoại lệ) được ném ra (ghi rõ tên lỗi, ví dụ `ValidationError`, `Http404`, `KeyError`).
  - Thay đổi dữ liệu bên ngoài (ghi vào cơ sở dữ liệu, sửa thuộc tính, gửi email).
- **Precondition**: điều kiện bắt buộc phải thỏa trước khi gọi unit (nếu có).
- **Thứ tự ưu tiên**: các dòng trong bảng Output phải phủ hết mọi trường hợp có thể xảy ra. Nếu nhiều dòng cùng thỏa một lúc, **dòng đứng trước được ưu tiên áp dụng**.
- **Ký hiệu thống nhất**:
  - `"rỗng"`: các giá trị mang nghĩa trống hoặc sai giống nhau khi unit kiểm tra (`None`, `""`, `[]`, `0`).
  - `"—"`: không áp dụng hoặc không cần tách thêm.
  - Rút gọn thông báo dài bằng `"…"` khi phần sau không làm đổi kết quả phân biệt.

---

# 3. ĐẦU VÀO

## 3.1. Thông tin unit
- Mã unit: `V2-126`
- Tên unit: `QuestionOrgaForm.__init__`
- Loại: `hàm khởi tạo (__init__)`
- Vị trí: `src/pretalx/submission/interfaces/forms/question.py`, dòng `440`–`461` · Độ phức tạp (CC): `4`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 440 |     def __init__(self, *args, event, option_formset=None, **kwargs):
 441 |         super().__init__(*args, **kwargs)
 442 |         self.event = event
 443 |         self.option_formset = option_formset
 444 |         self.instance.event = event
 445 |         self.target = self.instance.target
 446 |         self.fields["icon"].required = False
 447 |         self.fields["identifier"].required = False
 448 |         if self.target == QuestionTarget.REVIEWER:
 449 |             self.fields.pop("is_visible_to_reviewers")
 450 |         if self.target != QuestionTarget.SUBMISSION or not event.has_active_tracks:
 451 |             self.fields.pop("tracks")
 452 |         else:
 453 |             self.fields["tracks"].queryset = event.tracks.all()
 454 |         if (
 455 |             self.target != QuestionTarget.SUBMISSION
 456 |             or not event.submission_types.count()
 457 |         ):
 458 |             self.fields.pop("submission_types")
 459 |         else:
 460 |             self.fields["submission_types"].queryset = event.submission_types.all()
 461 |         self.fields["limit_teams"].queryset = event.teams.all()
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def __init__(self, *args, event, option_formset=None, **kwargs)`
- Đường dẫn import: `pretalx.submission.interfaces.forms.question`
- Thuộc lớp: `QuestionOrgaForm(ReadOnlyFlag, PretalxI18nModelForm)`
- Hàm khởi tạo của lớp: `def __init__(self, *args, event, option_formset=None, **kwargs)`
- Thuộc tính `self` được đọc/gán: `self.event`, `self.fields`, `self.instance`, `self.option_formset`, `self.target`
- Hàm/phương thức được gọi: `event.submission_types.all`, `event.submission_types.count`, `event.teams.all`, `event.tracks.all`, `self.fields.pop`, `super`, `super().__init__`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from pretalx.submission.models import QuestionTarget`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation)
- Driver gọi trực tiếp: `from pretalx.submission.interfaces.forms.question import QuestionOrgaForm; QuestionOrgaForm.__init__(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `1` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: phương thức lớp cha qua super() (thay bằng stub): super().__init__ | phương thức/thuộc tính của self/cls (đối tượng giả): self.fields.pop | gọi trên tham số đầu vào (driver truyền đối tượng giả): event.teams.all, event.tracks.all, event.submission_types.all, event.submission_types.count

---

# 4. YÊU CẦU ĐỐI VỚI ĐẶC TẢ

1. Mô tả **unit làm gì**, tuyệt đối **không** nhắc tới số dòng lệnh, tên biến tạm bên trong hàm, hay câu lệnh `if`/`else`.
2. Liệt kê **đầy đủ** các biến đầu vào truyền từ bên ngoài vào bảng **Input** (kèm đúng kiểu dữ liệu); **không** đưa biến cục bộ khai báo bên trong thân hàm vào bảng Input.
3. Mỗi dòng ở bảng **Output** phải rõ điều kiện và rõ kết quả; không viết chung chung như *"xử lý bình thường"* hay *"tùy trường hợp"*.
4. Nếu khi đọc mã phát hiện **điểm bất thường nghi ngờ có lỗi** (ví dụ: không kiểm tra giá trị `None`, có thể văng lỗi `KeyError`/`TypeError`, hoặc xử lý trái với thông báo mô tả), ghi rõ vào mục **Ghi chú**.
5. Viết tiếng Việt rõ ràng, mạch lạc; giữ nguyên tên biến/trường/lỗi của Python trong cặp dấu `` `...` ``.

---

# 5. CÁC BƯỚC THỰC HIỆN

1. Đọc chữ ký hàm, toàn bộ mã nguồn ở mục 3.2 và ngữ cảnh ở mục 3.3.
2. Ghi lại mọi nguồn dữ liệu unit đọc vào để lập bảng **Input** và chia rõ miền giá trị của từng nguồn.
3. Lần theo logic từ trên xuống dưới để lập bảng **Output** gồm từng điều kiện và kết quả tương ứng theo đúng thứ tự ưu tiên.
4. Kiểm tra lại xem còn tổ hợp đầu vào nào bị sót hoặc trùng lặp không; ghi các lưu ý hoặc lỗi nghi ngờ vào mục **Ghi chú**.

---

# 6. KẾT QUẢ CẦN TRẢ VỀ

Trình bày đúng mẫu sau:

### V2-126 `QuestionOrgaForm.__init__`
`submission/interfaces/forms/question.py:440-461` · hàm khởi tạo (__init__) · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| ... | ... | ... | ... |

**Output**: <kiểu trả về hoặc mô tả ngắn>

| Điều kiện | Kết quả |
|---|---|
| ... | ... |

**Precondition / Ghi chú** (chỉ ghi nếu có Precondition, điểm bất thường, hoặc tác dụng phụ):
- ...

---

# 7. LƯU Ý

- Chỉ suy luận từ mã nguồn và ngữ cảnh được cấp ở mục 3; không tự đoán thêm chức năng không có trong mã.
- Không tham khảo hoặc nhắc tới bộ test có sẵn của dự án (`src/tests/`).
