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
- Mã unit: `U066`
- Tên unit: `create_submission`
- Loại: `hàm`
- Vị trí: `src/pretalx/submission/domain/submission.py`, dòng `36`–`103` · Độ phức tạp (CC): `13`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  36 | def create_submission(
  37 |     *,
  38 |     submission,
  39 |     user,
  40 |     orga=False,
  41 |     speakers=(),
  42 |     tags=(),
  43 |     invite_addresses=(),
  44 |     send_initial_mails=False,
  45 | ):
  46 |     """Persist a new Submission and apply create-time side effects.
  47 | 
  48 |     ``user`` is the creator (for log attribution); ``orga=True`` marks the
  49 |     creation as an organiser action in the log.
  50 |     ``invite_addresses`` is routed through ``apply_invite_addresses`` (parked
  51 |     for drafts, dispatched as invitations otherwise).
  52 | 
  53 |     Access-code redemption is skipped for DRAFT proposals (they may be
  54 |     abandoned, so the code must remain available); ``submit_draft`` consumes
  55 |     it once the draft becomes real. Likewise the create log is silently
  56 |     dropped by ``Submission.log_action`` while the state is DRAFT, and
  57 |     re-fired by ``submit_draft``.
  58 | 
  59 |     With ``send_initial_mails=True``, schedules the speaker acknowledgment
  60 |     (and optional organiser notification).
  61 | 
  62 |     Creates with a non-DRAFT, non-SUBMITTED initial state (the orga
  63 |     creating an already-accepted talk, say) fire ``before_submission_state_change``
  64 |     first so plugins can veto. Initial DRAFT/SUBMITTED transitions skip the
  65 |     signal, mirroring ``set_submission_state``.
  66 |     """
  67 |     is_speaker_state = submission.state in (
  68 |         SubmissionStates.SUBMITTED,
  69 |         SubmissionStates.DRAFT,
  70 |     )
  71 |     if not is_speaker_state:
  72 |         responses = before_submission_state_change.send_robust(
  73 |             submission.event,
  74 |             submission=submission,
  75 |             new_state=submission.state,
  76 |             user=user,
  77 |         )
  78 |         exceptions = [r[1] for r in responses if isinstance(r[1], SubmissionError)]
  79 |         if exceptions:
  80 |             raise exceptions[0]
  81 |     if submission._state.adding:
  82 |         submission.save()
  83 |     if submission.state != SubmissionStates.DRAFT:
  84 |         submission_state_change.send_robust(
  85 |             submission.event, submission=submission, old_state=None, user=user
  86 |         )
  87 |     update_talk_slots(submission)
  88 |     if tags:
  89 |         submission.tags.set(tags)
  90 |     # Initial speakers are folded into the ``.create`` log entry below;
  91 |     # passing no ``log_user`` to ``add_speaker`` skips its own
  92 |     # ``speakers.add`` log so the audit trail isn't duplicated.
  93 |     for speaker_user in speakers:
  94 |         add_speaker(submission, speaker_user.get_speaker(submission.event))
  95 |     submission.log_action(".create", person=user, orga=orga)
  96 |     if submission.image:
  97 |         submission.process_image("image")
  98 |     if submission.access_code and submission.state != SubmissionStates.DRAFT:
  99 |         redeem_access_code(submission.access_code)
 100 |     apply_invite_addresses(submission, invite_addresses, sender=user)
 101 |     if send_initial_mails:
 102 |         queue_initial_mails(submission, person=user)
 103 |     return submission
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def create_submission(*, submission, user, orga=False, speakers=(), tags=(), invite_addresses=(), send_initial_mails=False)`
- Đường dẫn import: `pretalx.submission.domain.submission`
- Hàm/phương thức được gọi: `add_speaker`, `apply_invite_addresses`, `before_submission_state_change.send_robust`, `isinstance`, `queue_initial_mails`, `redeem_access_code`, `speaker_user.get_speaker`, `submission.log_action`, `submission.process_image`, `submission.save`, `submission.tags.set`, `submission_state_change.send_robust`, `update_talk_slots`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from pretalx.common.exceptions import SubmissionError`
  - `from pretalx.submission.domain.access_code import redeem_access_code`
  - `from pretalx.submission.enums import SubmissionStates`
  - `from pretalx.submission.signals import before_submission_state_change`
  - `from pretalx.submission.signals import submission_state_change`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)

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

### U066 `create_submission`
`submission/domain/submission.py:36-103` · hàm · CC 13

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
