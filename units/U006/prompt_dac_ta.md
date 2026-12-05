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
- Mã unit: `U006`
- Tên unit: `ReviewTable.__init__`
- Loại: `hàm khởi tạo (__init__)`
- Vị trí: `src/pretalx/orga/tables/submission.py`, dòng `606`–`709` · Độ phức tạp (CC): `27`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 606 |     def __init__(
 607 |         self,
 608 |         *args,
 609 |         can_see_all_reviews=None,
 610 |         is_reviewer=None,
 611 |         can_view_speakers=None,
 612 |         can_accept_submissions=None,
 613 |         independent_categories=None,
 614 |         aggregate_method=None,
 615 |         request_user=None,
 616 |         **kwargs,
 617 |     ):
 618 |         event = kwargs.get("event")
 619 |         user = kwargs.get("user")
 620 |         self.request_user = request_user or user
 621 |         has_user = bool(event and user and user.pk)
 622 |         if aggregate_method is None:
 623 |             aggregate_method = (
 624 |                 event.review_settings["aggregate_method"] if event else "mean"
 625 |             )
 626 |         if can_see_all_reviews is None:
 627 |             can_see_all_reviews = self.get_can_see_all_reviews(event, user)
 628 |         if is_reviewer is None:
 629 |             is_reviewer = has_user and (
 630 |                 user.has_perm("submission.create_review", event)
 631 |                 or Review.objects.filter(user=user, submission__event=event).exists()
 632 |             )
 633 |         if can_view_speakers is None:
 634 |             can_view_speakers = has_user and user.has_perm(
 635 |                 "person.reviewer_list_speakerprofile", event
 636 |             )
 637 |         if can_accept_submissions is None:
 638 |             can_accept_submissions = (
 639 |                 has_user
 640 |                 and user.has_perm("submission.accept_or_reject_submission", event)
 641 |                 and event.submissions.filter(state=SubmissionStates.SUBMITTED).exists()
 642 |             )
 643 |         if independent_categories is None:
 644 |             independent_categories = (
 645 |                 event.score_categories.filter(is_independent=True, active=True)
 646 |                 if event
 647 |                 else []
 648 |             )
 649 |         self.aggregate_method = aggregate_method
 650 |         self.can_see_all_reviews = can_see_all_reviews
 651 |         self.is_reviewer = is_reviewer
 652 |         self.can_view_speakers = can_view_speakers
 653 |         self.can_accept_submissions = can_accept_submissions
 654 |         self.independent_categories = list(independent_categories)
 655 | 
 656 |         extra_columns = []
 657 |         for category in self.independent_categories:
 658 |             column_name = f"independent_score_{category.pk}"
 659 |             extra_columns.append(
 660 |                 (
 661 |                     column_name,
 662 |                     IndependentScoreColumn(
 663 |                         verbose_name=category.name,
 664 |                         category=category,
 665 |                         attrs={"td": {"class": "numeric text-center"}},
 666 |                     ),
 667 |                 )
 668 |             )
 669 | 
 670 |         if self.can_accept_submissions:
 671 |             header_html = render_to_string(
 672 |                 "orga/tables/columns/review_actions_header.html", {"table": self}
 673 |             )
 674 |             extra_columns.append(
 675 |                 (
 676 |                     "actions",
 677 |                     TemplateColumn(
 678 |                         template_name="orga/tables/columns/review_actions.html",
 679 |                         verbose_name=mark_safe(header_html),  # noqa: S308  -- static icon markup
 680 |                         orderable=False,
 681 |                         exclude_from_export=True,
 682 |                         attrs={"td": {"class": "nowrap"}},
 683 |                     ),
 684 |                 )
 685 |             )
 686 | 
 687 |         kwargs.setdefault("extra_columns", []).extend(extra_columns)
 688 |         super().__init__(*args, **kwargs)
 689 | 
 690 |         if self.can_see_all_reviews:
 691 |             if aggregate_method == "median":
 692 |                 self.exclude.append("mean_score")
 693 |             else:
 694 |                 self.exclude.append("median_score")
 695 |         else:
 696 |             self.exclude.extend(["median_score", "mean_score"])
 697 | 
 698 |         if not self.is_reviewer:
 699 |             self.exclude.append("user_score")
 700 | 
 701 |         if not self.can_view_speakers:
 702 |             self.exclude.append("speakers")
 703 | 
 704 |         if (
 705 |             "tags" not in self.exclude
 706 |             and not self.for_export
 707 |             and not (self.filterset and self.filterset.is_set("tags"))
 708 |         ):
 709 |             self.exclude.append("tags")
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def __init__(self, *args, can_see_all_reviews=None, is_reviewer=None, can_view_speakers=None, can_accept_submissions=None, independent_categories=None, aggregate_method=None, request_user=None, **kwargs)`
- Đường dẫn import: `pretalx.orga.tables.submission`
- Thuộc lớp: `ReviewTable(SubmissionValuesMixin, QuestionColumnMixin, PretalxTable)`
- Hàm khởi tạo của lớp: `def __init__(self, *args, can_see_all_reviews=None, is_reviewer=None, can_view_speakers=None, can_accept_submissions=None, independent_categories=None, aggregate_method=None, request_user=None, **kwargs)`
- Thuộc tính `self` được đọc/gán: `self.aggregate_method`, `self.can_accept_submissions`, `self.can_see_all_reviews`, `self.can_view_speakers`, `self.exclude`, `self.filterset`, `self.for_export`, `self.get_can_see_all_reviews`, `self.independent_categories`, `self.is_reviewer`, `self.request_user`
- Hàm/phương thức được gọi: `IndependentScoreColumn`, `Review.objects.filter`, `Review.objects.filter(user=user, submission__event=event).e…`, `TemplateColumn`, `bool`, `event.score_categories.filter`, `event.submissions.filter`, `event.submissions.filter(state=SubmissionStates.SUBMITTED).…`, `extra_columns.append`, `kwargs.get`, `kwargs.setdefault`, `kwargs.setdefault('extra_columns', []).extend`, `list`, `mark_safe`, `render_to_string`, `self.exclude.append`, `self.exclude.extend`, `self.filterset.is_set`, `self.get_can_see_all_reviews`, `super`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.template.loader import render_to_string`
  - `from django.utils.safestring import mark_safe`
  - `from pretalx.common.tables import IndependentScoreColumn`
  - `from pretalx.common.tables import TemplateColumn`
  - `from pretalx.submission.enums import SubmissionStates`
  - `from pretalx.submission.models import Review`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)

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

### U006 `ReviewTable.__init__`
`orga/tables/submission.py:606-709` · hàm khởi tạo (__init__) · CC 27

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
