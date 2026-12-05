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
- Mã unit: `U086`
- Tên unit: `ReviewViewSet.get_queryset`
- Loại: `phương thức`
- Vị trí: `src/pretalx/api/views/review.py`, dòng `109`–`161` · Độ phức tạp (CC): `11`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 109 |     def get_queryset(self):
 110 |         if not self.event or self.request.user.is_anonymous:
 111 |             # This happens only during API doc generation
 112 |             return Review.objects.none()
 113 | 
 114 |         queryset = (
 115 |             Review.objects.filter(
 116 |                 submission__event=self.request.event,
 117 |                 submission__in=self.visible_submissions,
 118 |             )
 119 |             .select_related("submission", "submission__event", "user")
 120 |             .with_scores()
 121 |             .prefetch_related(
 122 |                 Prefetch(
 123 |                     "answers",
 124 |                     queryset=Answer.objects.select_related(
 125 |                         "submission", "speaker"
 126 |                     ).prefetch_related("options"),
 127 |                 )
 128 |             )
 129 |             .order_by("pk")
 130 |         )
 131 |         expand = self.request.query_params.get("expand", "")
 132 |         if any(field.strip().startswith("submission") for field in expand.split(",")):
 133 |             queryset = queryset.select_related(
 134 |                 "submission__submission_type", "submission__track"
 135 |             ).prefetch_related("submission__resources")
 136 |         if self.check_expanded_fields("scores.category"):
 137 |             queryset = queryset.prefetch_related("scores__category__limit_tracks")
 138 |         if self.check_expanded_fields("submission.speakers"):
 139 |             queryset = queryset.prefetch_related(
 140 |                 Prefetch(
 141 |                     "submission__speakers__submissions",
 142 |                     queryset=self.visible_submissions,
 143 |                 )
 144 |             )
 145 |         if fields := self.check_expanded_fields(
 146 |             "submission.track", "submission.submission_type", "user"
 147 |         ):
 148 |             queryset = queryset.select_related(
 149 |                 *[field.replace(".", "__") for field in fields]
 150 |             )
 151 |         if fields := self.check_expanded_fields(
 152 |             "submission.tags", "submission.assigned_reviewers", "submission.speakers"
 153 |         ):
 154 |             expanded_paths = {"submission.speakers": "submission__speakers__user"}
 155 |             queryset = queryset.prefetch_related(
 156 |                 *[
 157 |                     expanded_paths.get(field, field.replace(".", "__"))
 158 |                     for field in fields
 159 |                 ]
 160 |             )
 161 |         return queryset
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def get_queryset(self)`
- Đường dẫn import: `pretalx.api.views.review`
- Thuộc lớp: `ReviewViewSet(ActivityLogMixin, PretalxViewSetMixin, viewsets.ModelViewSet)`
- Thuộc tính `self` được đọc/gán: `self.check_expanded_fields`, `self.event`, `self.request`, `self.visible_submissions`
- Hàm/phương thức được gọi: `Answer.objects.select_related`, `Answer.objects.select_related('submission', 'speaker').pref…`, `Prefetch`, `Review.objects.filter`, `Review.objects.filter(submission__event=self.request.event,…`, `Review.objects.none`, `any`, `expand.split`, `expanded_paths.get`, `field.replace`, `field.strip`, `field.strip().startswith`, `queryset.prefetch_related`, `queryset.select_related`, `queryset.select_related('submission__submission_type', 'sub…`, `self.check_expanded_fields`, `self.request.query_params.get`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.db.models import Prefetch`
  - `from pretalx.submission.models import Answer`
  - `from pretalx.submission.models import Review`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)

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

### U086 `ReviewViewSet.get_queryset`
`api/views/review.py:109-161` · phương thức · CC 11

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
