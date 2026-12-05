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
- Mã unit: `V2-117`
- Tên unit: `ReviewAssignmentForm.__init__`
- Loại: `hàm khởi tạo (__init__)`
- Vị trí: `src/pretalx/orga/forms/review.py`, dòng `36`–`70` · Độ phức tạp (CC): `4`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  36 |     def __init__(
  37 |         self,
  38 |         *args,
  39 |         event=None,
  40 |         review_mapping=None,
  41 |         submissions=None,
  42 |         reviewers=None,
  43 |         **kwargs,
  44 |     ):
  45 |         self.event = event
  46 |         self.review_mapping = review_mapping or {}
  47 |         self.reviewers = (
  48 |             reviewers
  49 |             if reviewers is not None
  50 |             else self.event.reviewers.order_by("name")
  51 |         ).prefetch_related("assigned_reviews", "teams", "teams__limit_tracks")
  52 |         self.submissions = (
  53 |             (
  54 |                 submissions
  55 |                 if submissions is not None
  56 |                 else self.event.submissions.order_by("title")
  57 |             )
  58 |             .select_related("track")
  59 |             .prefetch_related("assigned_reviewers")
  60 |         )
  61 |         self.reviewers_by_track = defaultdict(set)
  62 |         for team in event_reviewer_teams(self.event).prefetch_related(
  63 |             "members", "limit_tracks"
  64 |         ):
  65 |             if team.limit_tracks.exists():
  66 |                 for track in team.limit_tracks.all():
  67 |                     self.reviewers_by_track[track].update(team.members.all())
  68 |             else:
  69 |                 self.reviewers_by_track[None].update(team.members.all())
  70 |         super().__init__(*args, **kwargs)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def __init__(self, *args, event=None, review_mapping=None, submissions=None, reviewers=None, **kwargs)`
- Đường dẫn import: `pretalx.orga.forms.review`
- Thuộc lớp: `ReviewAssignmentForm(forms.Form)`
- Hàm khởi tạo của lớp: `def __init__(self, *args, event=None, review_mapping=None, submissions=None, reviewers=None, **kwargs)`
- Thuộc tính `self` được đọc/gán: `self.event`, `self.review_mapping`, `self.reviewers`, `self.reviewers_by_track`, `self.submissions`
- Hàm/phương thức được gọi: `(reviewers if reviewers is not None else self.event.reviewe…`, `(submissions if submissions is not None else self.event.sub…`, `defaultdict`, `event_reviewer_teams`, `event_reviewer_teams(self.event).prefetch_related`, `self.event.reviewers.order_by`, `self.event.submissions.order_by`, `self.reviewers_by_track[None].update`, `self.reviewers_by_track[track].update`, `super`, `super().__init__`, `team.limit_tracks.all`, `team.limit_tracks.exists`, `team.members.all`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from collections import defaultdict`
  - `from pretalx.event.domain.queries.team import event_reviewer_teams`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation)
- Driver gọi trực tiếp: `from pretalx.orga.forms.review import ReviewAssignmentForm; ReviewAssignmentForm.__init__(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `3` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): event_reviewer_teams(self.event).prefetch_related, event_reviewer_teams | phương thức lớp cha qua super() (thay bằng stub): super().__init__ | phương thức/thuộc tính của self/cls (đối tượng giả): self.reviewers_by_track[None].update, self.event.reviewers.order_by, self.reviewers_by_track[track].update, self.event.submissions.order_by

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

### V2-117 `ReviewAssignmentForm.__init__`
`orga/forms/review.py:36-70` · hàm khởi tạo (__init__) · CC 4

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
