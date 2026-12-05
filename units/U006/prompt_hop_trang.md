# 1. NHIỆM VỤ

Bạn là kỹ sư kiểm thử phần mềm. Hãy thiết kế bộ test cho **một hàm hoặc phương thức Python** (gọi là **unit**) ở mục 3 theo phương pháp **kiểm thử luồng điều khiển (CFT)**, sao cho đạt **100% độ phủ nhánh C2**, rồi viết bộ test đó thành **mã nguồn `pytest`** chạy được trong thư mục `kiemthu_tests/Unit/bo_test_c2/`.

- Dự án: **pretalx** (viết bằng Python 3.13 và Django).
- Bộ test cần **kiểm tra đúng kết quả thực tế** của hàm (dùng câu lệnh `assert` hoặc `pytest.raises(...)`), không chỉ gọi hàm cho chạy qua dòng lệnh.

---

# 2. KHÁI NIỆM

- **CFG (đồ thị luồng điều khiển)**: sơ đồ các bước chạy của hàm.
  - Mỗi **node** (đánh số `1, 2, 3, ...`) là một đoạn lệnh chạy liền nhau hoặc một chỗ rẽ nhánh; mũi tên `→` nối các node theo thứ tự thực thi từ `START` tới `EXIT`.
- **Điểm rẽ nhánh**: câu lệnh nơi chương trình chọn hướng đi theo một điều kiện: `if`, `elif`, vòng lặp `for` / `while`, `match/case`.
  - Mỗi `if` / `elif` / `while` có **2 nhánh**: điều kiện `Đúng` (đi vào thân lệnh) và điều kiện `Sai` (bỏ qua thân lệnh).
  - Mỗi vòng `for` có **2 nhánh**: `lặp` (vào thân vòng lặp) và `thoát vòng lặp` (hết phần tử để lặp).
  - Mỗi `match/case` có **2 nhánh**: `khớp` và `không khớp`.
  - Điều kiện ghép trên cùng dòng `if` như `a and b`, `a or b` được công cụ đo phủ tính là **một** điểm rẽ nhánh (gồm nhánh `Đúng` và nhánh `Sai` của cả câu lệnh `if`).
- **Độ phức tạp vòng `V(G)`**:
  - `V(G) = E − N + 2P`, với `N` là tổng số khối trong đồ thị (tính cả `START` và `EXIT`), `E` là tổng số mũi tên nối, `P` là số phần tách rời (thường bằng `1`).
  - Khi đồ thị liền mạch: `V(G) = số điểm rẽ nhánh + 1`.
- **Độ phủ C2 (phủ nhánh)**: mọi nhánh của mọi điểm rẽ nhánh mà công cụ `coverage.py` đo được đều phải được chạy qua ít nhất 1 lần.
  - `C2 = số nhánh đã chạy qua / tổng số nhánh đo được × 100%`.
  - C2 chặt hơn C1 (chỉ yêu cầu mỗi câu lệnh chạy ít nhất 1 lần). Ví dụ `if x > 0: y = 1`: chỉ cần `x > 0` là đạt 100% C1, nhưng C2 cần thêm 1 test với `x <= 0` để đi qua nhánh `Sai`.
- **Test path (đường kiểm thử)**: một đường đi hoàn chỉnh trên CFG từ `START` tới `EXIT`, ghi rõ ở mỗi điểm rẽ nhánh đi theo nhánh nào (ví dụ: `node 1 (L365): Đúng → L371`).
- **Nhánh không thể đi tới**: nhánh mà không có dữ liệu đầu vào nào làm chương trình đi vào được (ví dụ hai điều kiện mâu thuẫn nhau). Nếu gặp phải ghi rõ lý do.
- **Quy tắc kiểm thử vòng lặp**:
  - **Vòng lặp có giới hạn số lần lặp `n`** (ví dụ `for` duyệt danh sách hoặc khoảng có cận trên `n`): kiểm thử với **0, 1, 2, một số ở giữa, `n - 1`, `n`** lần lặp (thêm `n + 1` nếu đầu vào cho phép vượt cận).
  - **Vòng lặp không có giới hạn cố định** (`while` lặp tới khi thỏa điều kiện): kiểm thử **0, 1, 2** lần lặp và **mỗi cách thoát vòng lặp** (`break`, `return`, điều kiện sai) ít nhất 1 lần.
  - Số lần lặp nào không thực hiện được phải ghi rõ lý do.
- **Quy định định dạng kiểu dữ liệu khi chọn giá trị đầu vào**:
  - `int`: số nguyên chuẩn, bước nhảy `±1`.
  - `float` / `Decimal`: trình bày **2 chữ số sau dấu phẩy**, bước nhảy cận ngưỡng `±0.01` (ví dụ `2.24`, `2.25`, `2.26`).
  - `str` / `list` / `set` / `dict`: kích thước nhỏ gọn (tối đa 5 phần tử trừ khi điều kiện đường đi bắt buộc lớn hơn), bước nhảy `±1` ký tự/phần tử.
  - `date`: `YYYY-MM-DD`, bước nhảy `±1 ngày`; `datetime`: `YYYY-MM-DD HH:MM:SS` (UTC, cố định bằng `@freeze_time`), bước nhảy `±1 giây`.
  - Chỉ chọn dữ liệu trên **các biến truyền vào / thuộc tính đầu vào**, không tự sửa trực tiếp biến cục bộ bên trong hàm.
- **Trường hợp `C2 = N/A` (hàm có quyết định nằm gọn trong một biểu thức)**:
  - Trong Python, các quyết định viết gọn trong một biểu thức (`a and b`, `a or b`, `x if c else y`, hoặc `for`/`if` trong biểu thức tạo danh sách/từ điển) không tạo mũi tên rẽ nhánh giữa hai dòng lệnh nên `coverage.py` báo `0 nhánh (C2 = N/A)`.
  - Với trường hợp này, mục 3.2 sẽ cung cấp **danh sách điều kiện con** để bạn thiết kế test sao cho mỗi điều kiện con đều nhận đủ hai kết quả (`Đúng`/`Sai` hoặc `lặp`/`thoát`).

---

# 3. ĐẦU VÀO

## 3.1. Unit cần test
- Mã unit: `U006`
- Tên unit: `ReviewTable.__init__`
- Loại: `hàm khởi tạo (__init__)`
- Vị trí: `src/pretalx/orga/tables/submission.py`, dòng `606`–`709`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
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

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 13 (Tổng nhánh C2: 26; N = 30, E = 41, V(G) = 14)

START → 1
1   L618–622: event = kwargs.get("event") … if aggregate_method is None:   đúng → 2   sai → 3
2   L623: aggregate_method = (   → 3
3   L626: if can_see_all_reviews is None:   đúng → 4   sai → 5
4   L627: can_see_all_reviews = self.get_can_see_all_reviews(event, user)   → 5
5   L628: if is_reviewer is None:   đúng → 6   sai → 7
6   L629: is_reviewer = has_user and (   → 7
7   L633: if can_view_speakers is None:   đúng → 8   sai → 9
8   L634: can_view_speakers = has_user and user.has_perm(   → 9
9   L637: if can_accept_submissions is None:   đúng → 10   sai → 11
10  L638: can_accept_submissions = (   → 11
11  L643: if independent_categories is None:   đúng → 12   sai → 13
12  L644: independent_categories = (   → 13
13  L649–656: self.aggregate_method = aggregate_method … extra_columns = []   → 14
14  L657: for category in self.independent_categories:   lặp → 15   thoát vòng lặp → 16
15  L658–659: column_name = f"independent_score_{category.… … extra_columns.append(   → 14
16  L670: if self.can_accept_submissions:   đúng → 17   sai → 18
17  L671: header_html = render_to_string(
18  L687–690: kwargs.setdefault("extra_columns", []).exten… … if self.can_see_all_reviews:   đúng → 19   sai → 22
19  L691: if aggregate_method == "median":   đúng → 20   sai → 21
20  L692: self.exclude.append("mean_score")   → 23
21  L694: self.exclude.append("median_score")   → 23
22  L696: self.exclude.extend(["median_score", "mean_score"])   → 23
23  L698: if not self.is_reviewer:   đúng → 24   sai → 25
24  L699: self.exclude.append("user_score")   → 25
25  L701: if not self.can_view_speakers:   đúng → 26   sai → 27
26  L702: self.exclude.append("speakers")   → 27
27  L704: if (   đúng → 28   sai → EXIT
28  L709: self.exclude.append("tags")   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L622→L623 (Đúng)
  2. L622→L626 (Sai)
  3. L626→L627 (Đúng)
  4. L626→L628 (Sai)
  5. L628→L629 (Đúng)
  6. L628→L633 (Sai)
  7. L633→L634 (Đúng)
  8. L633→L637 (Sai)
  9. L637→L638 (Đúng)
  10. L637→L643 (Sai)
  11. L643→L644 (Đúng)
  12. L643→L649 (Sai)
  13. L657→L658 (lặp)
  14. L657→L670 (thoát vòng lặp)
  15. L670→L671 (Đúng)
  16. L670→L687 (Sai)
  17. L690→L691 (Đúng)
  18. L690→L696 (Sai)
  19. L691→L692 (Đúng)
  20. L691→L694 (Sai)
  21. L698→L699 (Đúng)
  22. L698→L701 (Sai)
  23. L701→L702 (Đúng)
  24. L701→L704 (Sai)
  25. L704→L709 (Đúng)
  26. L704→thoát hàm (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U006_ReviewTable___init.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.orga.tables.submission`
- Chữ ký gọi: `def __init__(self, *args, can_see_all_reviews=None, is_reviewer=None, can_view_speakers=None, can_accept_submissions=None, independent_categories=None, aggregate_method=None, request_user=None, **kwargs)`
- Phương thức của lớp `ReviewTable`
  - Hàm khởi tạo gốc: `def __init__(self, *args, can_see_all_reviews=None, is_reviewer=None, can_view_speakers=None, can_accept_submissions=None, independent_categories=None, aggregate_method=None, request_user=None, **kwargs)`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)

---

# 4. YÊU CẦU ĐỐI VỚI BỘ TEST

1. **Phủ 100% nhánh C2**: mọi nhánh (đúng và sai / lặp và thoát) trong CFG ở mục 3.2 đều phải có ít nhất 1 test đi qua (nếu `C2 = N/A`, phủ hết các kết quả của từng điều kiện con).
2. **Dùng ít test nhất có thể**: một test nên đi qua nhiều nhánh chưa được phủ; có thể gom các trường hợp cùng cấu trúc bằng `@pytest.mark.parametrize`.
3. **Mỗi test ứng với một test path**: ghi rõ đường đi qua các node và các nhánh mà test đó phủ.
4. **Dữ liệu đầu vào rõ ràng, đúng định dạng kiểu dữ liệu và tái lập được**:
   - Tuân thủ quy định định dạng ở mục 2 (`int` bước `±1`, `float` 2 chữ số sau dấu phẩy bước `±0.01`, `date` `±1 ngày`, `datetime` `±1 giây`, tập hợp nhỏ gọn).
   - Nếu dùng thời gian hiện tại, cố định bằng `@freeze_time(...)` hoặc dùng độ lệch ngày cố định (`timedelta`).
   - Không phụ thuộc mạng, không đọc file ngoài dự kiến; nếu dùng số ngẫu nhiên phải đặt seed cố định.
5. **Kiểm tra kết quả trả về / ngoại lệ**: mỗi test phải có câu lệnh kiểm tra `assert` hoặc `pytest.raises(...)`.

---

# 5. CÁC BƯỚC THỰC HIỆN

1. Đọc mã nguồn (mục 3.1) và CFG / bảng điều kiện (mục 3.2).
2. Liệt kê tất cả các nhánh cần phủ (hoặc các điều kiện con nếu `C2 = N/A`).
3. Chọn các test path từ `START` tới `EXIT` sao cho phủ hết mọi nhánh có thể đi tới.
4. Với mỗi test path: xác định điều kiện đường đi → chọn bộ `Input` cụ thể thỏa điều kiện đó → xác định `Expected Output (EO)`.
5. Viết code `pytest` hoàn chỉnh, kiểm tra lại từng nhánh ở mục 3.2 xem đã có test phủ hết chưa.

---

# 6. KẾT QUẢ CẦN TRẢ VỀ

**A. Test paths**

| Path | Đường đi (theo số node) | Các nhánh C2 / điều kiện đi qua |
|---|---|---|
| `P1` | `START → 1 → 2 → ... → EXIT` | `node 1 (L...): Đúng; ...` |

**B. Bộ test case**

| Test Case ID | Path | Input | Expected Output (EO) (`assert`) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| `U006-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U006_ReviewTable___init.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
