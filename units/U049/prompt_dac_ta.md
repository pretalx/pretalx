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
- Mã unit: `U049`
- Tên unit: `set_submission_state`
- Loại: `hàm`
- Vị trí: `src/pretalx/submission/domain/submission.py`, dòng `190`–`265` · Độ phức tạp (CC): `15`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 190 | def set_submission_state(
 191 |     submission, new_state, *, person=None, orga=False, from_pending=False
 192 | ):
 193 |     """Transition a submission to ``new_state`` and persist.
 194 | 
 195 |     Handles the full lifecycle of a state change, including
 196 |     - ``before_submission_state_change`` veto signal (except for DRAFTs)
 197 |     - data handling, e.g. clearing ``is_featured`` in rejection states
 198 |     - database write
 199 |     - slot reconciliation
 200 |     - logging
 201 |     - state change email generation
 202 |     - ``submission_state_change`` signal
 203 | 
 204 |     When the old state and the new state are the same, none of this applies
 205 |     and only the pending state is cleared.
 206 |     """
 207 |     previous = submission.state
 208 |     if previous == new_state:
 209 |         set_pending_state(submission, None)
 210 |         return
 211 | 
 212 |     is_initial_submit = new_state == SubmissionStates.SUBMITTED and previous in (
 213 |         None,
 214 |         SubmissionStates.DRAFT,
 215 |     )
 216 |     if not is_initial_submit:
 217 |         responses = before_submission_state_change.send_robust(
 218 |             submission.event, submission=submission, new_state=new_state, user=person
 219 |         )
 220 |         exceptions = [r[1] for r in responses if isinstance(r[1], SubmissionError)]
 221 |         if exceptions:
 222 |             raise exceptions[0]
 223 | 
 224 |     submission.state = new_state
 225 |     submission.pending_state = None
 226 |     update_fields = ["state", "pending_state"]
 227 |     if new_state in (
 228 |         SubmissionStates.REJECTED,
 229 |         SubmissionStates.CANCELED,
 230 |         SubmissionStates.WITHDRAWN,
 231 |     ):
 232 |         submission.is_featured = False
 233 |         update_fields.append("is_featured")
 234 | 
 235 |     submission.save(update_fields=update_fields)
 236 |     update_talk_slots(submission)
 237 |     if (
 238 |         previous in SubmissionStates.accepted_states
 239 |         or new_state in SubmissionStates.accepted_states
 240 |     ):
 241 |         transaction.on_commit(
 242 |             lambda: invalidate_unreleased_schedule_changes(submission.event)
 243 |         )
 244 | 
 245 |     if not is_initial_submit:
 246 |         submission.log_action(
 247 |             SubmissionStates.log_actions[new_state],
 248 |             person=person,
 249 |             orga=orga,
 250 |             data={"previous": previous, "from_pending": from_pending},
 251 |         )
 252 |         # Acceptance / rejection generates a decision mail. Un-confirming
 253 |         # (CONFIRMED → ACCEPTED) skips it; the speaker already got that mail.
 254 |         if new_state == SubmissionStates.REJECTED or (
 255 |             new_state == SubmissionStates.ACCEPTED
 256 |             and previous != SubmissionStates.CONFIRMED
 257 |         ):
 258 |             send_state_mail(submission)
 259 | 
 260 |     submission_state_change.send_robust(
 261 |         submission.event,
 262 |         submission=submission,
 263 |         old_state=previous if previous != SubmissionStates.DRAFT else None,
 264 |         user=person,
 265 |     )
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def set_submission_state(submission, new_state, *, person=None, orga=False, from_pending=False)`
- Đường dẫn import: `pretalx.submission.domain.submission`
- Hàm/phương thức được gọi: `before_submission_state_change.send_robust`, `invalidate_unreleased_schedule_changes`, `isinstance`, `send_state_mail`, `set_pending_state`, `submission.log_action`, `submission.save`, `submission_state_change.send_robust`, `transaction.on_commit`, `update_fields.append`, `update_talk_slots`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.db import transaction`
  - `from pretalx.common.exceptions import SubmissionError`
  - `from pretalx.schedule.domain.changes import invalidate_unreleased_schedule_changes`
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

### U049 `set_submission_state`
`submission/domain/submission.py:190-265` · hàm · CC 15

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
