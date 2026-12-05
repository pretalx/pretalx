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
- Mã unit: `U040`
- Tên unit: `SubmitWizard.done`
- Loại: `phương thức`
- Vị trí: `src/pretalx/cfp/views/wizard.py`, dòng `114`–`161` · Độ phức tạp (CC): `16`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 114 |     def done(self, request, draft=False, steps=None):
 115 |         code = cfp_session(request).get("code")
 116 |         if (
 117 |             code
 118 |             and request.user.is_authenticated
 119 |             and Submission.all_objects.filter(
 120 |                 event=request.event, code=code, speakers__user=request.user
 121 |             )
 122 |             .exclude(state=SubmissionStates.DRAFT)
 123 |             .exists()
 124 |         ):
 125 |             # Preventing duplicate submissions by going directly to the submission list
 126 |             return redirect(request.event.urls.user_submissions)
 127 | 
 128 |         # We are done, or at least we finished the last step. Time to check results.
 129 |         valid_steps = []
 130 |         steps = steps or request.event.cfp_flow.steps
 131 |         for step in steps:
 132 |             if step.is_applicable(request):
 133 |                 if not step.is_completed(request):
 134 |                     query = {"draft": 1} if draft else None
 135 |                     return redirect(step.get_step_url(request, query=query))
 136 |                 valid_steps.append(step)
 137 | 
 138 |         # We prevent concurrent submissions
 139 |         tmpid = request.resolver_match.kwargs["tmpid"]
 140 |         lock_key = f"cfp_submit:{request.session.session_key}:{tmpid}"
 141 |         if not draft and not cache.add(lock_key, True, timeout=60):
 142 |             return redirect(request.event.urls.user_submissions)
 143 | 
 144 |         # We are done, or at least the data checks out. Time to save results.
 145 |         try:
 146 |             request.event.cfp_flow.steps_dict["user"].done(request)
 147 |             if not draft and (
 148 |                 limit_message := submission_limit_message(request.event, request.user)
 149 |             ):
 150 |                 cache.delete(lock_key)
 151 |                 messages.error(request, limit_message)
 152 |                 draft = True
 153 |             for step in valid_steps:
 154 |                 if step.identifier != "user":
 155 |                     step.done(request, draft=draft)
 156 |         except Exception:
 157 |             cache.delete(lock_key)
 158 |             raise
 159 |         cfp_session(request)["code"] = request.submission.code
 160 | 
 161 |         return redirect(request.event.urls.user_submissions)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def done(self, request, draft=False, steps=None)`
- Đường dẫn import: `pretalx.cfp.views.wizard`
- Thuộc lớp: `SubmitWizard(EventPageMixin, View)`
- Hàm/phương thức được gọi: `Submission.all_objects.filter`, `Submission.all_objects.filter(event=request.event, code=cod…`, `cache.add`, `cache.delete`, `cfp_session`, `cfp_session(request).get`, `messages.error`, `redirect`, `request.event.cfp_flow.steps_dict['user'].done`, `step.done`, `step.get_step_url`, `step.is_applicable`, `step.is_completed`, `submission_limit_message`, `valid_steps.append`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.contrib import messages`
  - `from django.core.cache import cache`
  - `from django.shortcuts import redirect`
  - `from pretalx.cfp.flow import cfp_session`
  - `from pretalx.submission.domain.cfp import submission_limit_message`
  - `from pretalx.submission.models import Submission`
  - `from pretalx.submission.models import SubmissionStates`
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

### U040 `SubmitWizard.done`
`cfp/views/wizard.py:114-161` · phương thức · CC 16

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
