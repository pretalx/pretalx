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
- Mã unit: `V2-041`
- Tên unit: `questions_for_user`
- Loại: `hàm`
- Vị trí: `src/pretalx/submission/domain/queries/question.py`, dòng `53`–`90` · Độ phức tạp (CC): `7`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  53 | def questions_for_user(event, user):
  54 |     """Questions the user can see, with team-access filtering.
  55 | 
  56 |     A reviewer without submission edit perms is treated as a reviewer here
  57 |     regardless of any other perms (e.g. event settings) they may also hold,
  58 |     so they never see questions hidden from reviewers in review/listing views.
  59 |     """
  60 |     restricted_reviewer = (
  61 |         not user.is_anonymous
  62 |         and not user.has_perm("submission.orga_update_submission", event)
  63 |         and is_reviewer(user, event)
  64 |     )
  65 |     if restricted_reviewer and can_view_speaker_names(user, event):
  66 |         queryset = event.questions(manager="all_objects").filter(
  67 |             Q(is_visible_to_reviewers=True) | Q(target=QuestionTarget.REVIEWER),
  68 |             active=True,
  69 |         )
  70 |     elif restricted_reviewer:
  71 |         # Anonymised review phase: reviewers see only public questions
  72 |         queryset = event.questions.filter(is_public=True)
  73 |     elif user.has_perm("submission.update_question", event):
  74 |         # Organisers with edit permissions can see everything
  75 |         queryset = event.questions(manager="all_objects").all()
  76 |     elif user.has_perm("submission.orga_list_question", event):
  77 |         # Other team members can either view all active questions
  78 |         # or only questions open to reviewers
  79 |         queryset = event.questions(manager="all_objects").all()
  80 |     elif user.has_perm("submission.list_question", event):
  81 |         # Anonymous and low-perm users see public questions only
  82 |         queryset = event.questions.filter(is_public=True)
  83 |     else:
  84 |         return event.questions.none()
  85 | 
  86 |     if user.is_anonymous:
  87 |         team_filter = Q(limit_teams__isnull=True)
  88 |     else:
  89 |         team_filter = Q(limit_teams__isnull=True) | Q(limit_teams__in=user.teams.all())
  90 |     return queryset.filter(team_filter).select_related("event", "event__cfp").distinct()
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def questions_for_user(event, user)`
- Đường dẫn import: `pretalx.submission.domain.queries.question`
- Hàm/phương thức được gọi: `Q`, `can_view_speaker_names`, `event.questions`, `event.questions(manager='all_objects').all`, `event.questions(manager='all_objects').filter`, `event.questions.filter`, `event.questions.none`, `is_reviewer`, `queryset.filter`, `queryset.filter(team_filter).select_related`, `queryset.filter(team_filter).select_related('event', 'event…`, `user.has_perm`, `user.teams.all`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.db.models import Q`
  - `from pretalx.orga.rules import can_view_speaker_names`
  - `from pretalx.person.rules import is_reviewer`
  - `from pretalx.submission.enums import QuestionTarget`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.submission.domain.queries.question import questions_for_user; questions_for_user(...)`
- Số lời gọi cần thay bằng stub: `3` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): is_reviewer, can_view_speaker_names | truy cập CSDL qua ORM/transaction (thay bằng stub): Q | gọi trên tham số đầu vào (driver truyền đối tượng giả): event.questions(manager='all_objects').filter, user.has_perm, event.questions.filter, event.questions, event.questions(manager='all_objects').all, user.teams.all, … (+1)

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

### V2-041 `questions_for_user`
`submission/domain/queries/question.py:53-90` · hàm · CC 7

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
