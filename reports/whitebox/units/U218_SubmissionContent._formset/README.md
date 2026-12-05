# U218 · `SubmissionContent._formset`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/submission.py`](../../../../src/pretalx/orga/views/submission.py) dòng 576–596 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U218_SubmissionContent__formset.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U218_SubmissionContent__formset.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
575      @cached_property
576      def _formset(self):
577          if not self._resources_enabled:
578              return None
579          formset_class = inlineformset_factory(
580              Submission,
581              Resource,
582              form=ResourceForm,
583              formset=BaseModelFormSet,
584              can_delete=True,
585              extra=0,
586          )
587          return formset_class(
588              self.request.POST if self.request.method == "POST" else None,
589              files=self.request.FILES if self.request.method == "POST" else None,
590              queryset=(
591                  self.submission.resources.all()
592                  if self.submission
593                  else Resource.objects.none()
594              ),
595              prefix="resource",
596          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L577: if not self._resources_enabled"}
  B2["L578: return None"]
  B3["L579–587: formset_class = inlineformset… … return formset_class("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L577→L578 (Đúng) | U218-WB-01 |
| 2 | L577→L579 (Sai) | U218-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U218-WB-01 | Kịch bản dựng trong test: submission content formset disabled | assert view._formset is None | L577→L578 (Đúng) | Pass |
| U218-WB-02 | method='GET'; has_submission=False | assert isinstance(formset, _DummyFormsetClass); assert captured["prefix"] == "resource"; assert captured["queryset"] == ("existing-qs" if has_submission else "none-qs"); … (+4 assert) | L577→L579 (Sai) | Pass |

Test tương ứng (pytest node id):

- U218-WB-01: `Unit/bo_test_c2/test_U218_SubmissionContent__formset.py::test_submission_content_formset_disabled`
- U218-WB-02: `Unit/bo_test_c2/test_U218_SubmissionContent__formset.py::test_submission_content_formset_enabled[GET-False]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
