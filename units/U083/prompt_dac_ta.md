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
- Mã unit: `U083`
- Tên unit: `available_submission_types_for_submitter`
- Loại: `hàm`
- Vị trí: `src/pretalx/submission/domain/submission.py`, dòng `685`–`724` · Độ phức tạp (CC): `12`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 685 | def available_submission_types_for_submitter(event, *, access_code=None, instance=None):
 686 |     """Submission types a submitter may pick when creating or editing.
 687 | 
 688 |     Locks to the instance's current type once the proposal has moved past
 689 |     SUBMITTED or the CfP is closed; otherwise filters by access code, by
 690 |     per-type and global deadlines, and always includes the instance's
 691 |     current type so an existing selection survives a deadline.
 692 | 
 693 |     Returns the types and whether the access code determined them.
 694 |     """
 695 |     submission_types = event.submission_types
 696 |     if (
 697 |         instance
 698 |         and not instance._state.adding
 699 |         and (instance.state != SubmissionStates.SUBMITTED or not event.cfp.is_open)
 700 |     ):
 701 |         return submission_types.filter(pk=instance.submission_type_id), False
 702 | 
 703 |     restricted_by_access_code = False
 704 |     if access_code and access_code.submission_types.exists():
 705 |         restricted_by_access_code = True
 706 |         pks = set(access_code.submission_types.values_list("pk", flat=True))
 707 |     elif access_code:
 708 |         pks = set(
 709 |             submission_types.filter(requires_access_code=False).values_list(
 710 |                 "pk", flat=True
 711 |             )
 712 |         )
 713 |     else:
 714 |         queryset = submission_types.filter(requires_access_code=False)
 715 |         _now = now()
 716 |         if not event.cfp.deadline or event.cfp.deadline >= _now:
 717 |             queryset = queryset.exclude(deadline__lt=_now)
 718 |         else:
 719 |             queryset = queryset.filter(deadline__gte=_now)
 720 |         pks = set(queryset.values_list("pk", flat=True))
 721 | 
 722 |     if instance and not instance._state.adding:
 723 |         pks |= {instance.submission_type_id}
 724 |     return submission_types.filter(pk__in=pks), restricted_by_access_code
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def available_submission_types_for_submitter(event, *, access_code=None, instance=None)`
- Đường dẫn import: `pretalx.submission.domain.submission`
- Hàm/phương thức được gọi: `access_code.submission_types.exists`, `access_code.submission_types.values_list`, `now`, `queryset.exclude`, `queryset.filter`, `queryset.values_list`, `set`, `submission_types.filter`, `submission_types.filter(requires_access_code=False).values_…`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.utils.timezone import now`
  - `from pretalx.submission.enums import SubmissionStates`
- Phụ thuộc môi trường: Thời gian hiện tại (cố định bằng @freeze_time); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)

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

### U083 `available_submission_types_for_submitter`
`submission/domain/submission.py:685-724` · hàm · CC 12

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
