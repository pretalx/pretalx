# U215 · `ReviewSubmission.form_valid`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/review.py`](../../../../src/pretalx/orga/views/review.py) dòng 679–691 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 9 nút, E = 11 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 11 − 9 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 4 |
| File test | [`test_U215_ReviewSubmission_form_valid.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U215_ReviewSubmission_form_valid.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
679      def form_valid(self, form):
680          if not self.qform.is_valid():
681              messages.error(self.request, phrases.base.error_saving_changes)
682              return super().form_invalid(form)
683          if self.tags_form and not self.tags_form.is_valid():
684              messages.error(self.request, phrases.base.error_saving_changes)
685              return super().form_invalid(form)
686          result = super().form_valid(form)
687          self.qform.review = form.instance
688          self.qform.save()
689          if self.tags_form:
690              self.tags_form.save()
691          return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L680: if not self.qform.is_valid()"}
  B2["L681–682: messages.error(self.request, … … return super().form_invalid(f…"]
  B3{"L683: if self.tags_form and (not self.tags_form.is_valid())"}
  B4["L684–685: messages.error(self.request, … … return super().form_invalid(f…"]
  B5{"L686–689: if self.tags_form"}
  B6["L690: self.tags_form.save()"]
  B7["L691: return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L680→L681 (Đúng) | U215-WB-02 |
| 2 | L680→L683 (Sai) | U215-WB-01, U215-WB-03, U215-WB-04 |
| 3 | L683→L684 (Đúng) | U215-WB-03 |
| 4 | L683→L686 (Sai) | U215-WB-01, U215-WB-04 |
| 5 | L689→L690 (Đúng) | U215-WB-04 |
| 6 | L689→L691 (Sai) | U215-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U215-WB-01 | has_tags_form=False | assert result == "super-valid"; assert view.qform.review is form.instance; assert saved == (["qform", "tags"] if has_tags_form else ["qform"]) | L680→L683 (Sai); L683→L686 (Sai); L689→L691 (Sai) | Pass |
| U215-WB-02 | Kịch bản dựng trong test: review submission form valid invalid qform | assert view.form_valid(form) == ("invalid", form); assert len(error_msgs) == 1 | L680→L681 (Đúng) | Pass |
| U215-WB-03 | Kịch bản dựng trong test: review submission form valid invalid tags form | assert view.form_valid(form) == ("invalid", form); assert len(error_msgs) == 1 | L680→L683 (Sai); L683→L684 (Đúng) | Pass |
| U215-WB-04 | has_tags_form=True | assert result == "super-valid"; assert view.qform.review is form.instance; assert saved == (["qform", "tags"] if has_tags_form else ["qform"]) | L680→L683 (Sai); L683→L686 (Sai); L689→L690 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U215-WB-01: `Unit/bo_test_c2/test_U215_ReviewSubmission_form_valid.py::test_review_submission_form_valid_saves_qform_and_optional_tags[False]`
- U215-WB-02: `Unit/bo_test_c2/test_U215_ReviewSubmission_form_valid.py::test_review_submission_form_valid_invalid_qform`
- U215-WB-03: `Unit/bo_test_c2/test_U215_ReviewSubmission_form_valid.py::test_review_submission_form_valid_invalid_tags_form`
- U215-WB-04: `Unit/bo_test_c2/test_U215_ReviewSubmission_form_valid.py::test_review_submission_form_valid_saves_qform_and_optional_tags[True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
