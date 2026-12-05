# U372 · `EventReviewSettings.scores_formset`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/event.py`](../../../../src/pretalx/orga/views/event.py) dòng 423–439 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U372_EventReviewSettings_scores_formset.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U372_EventReviewSettings_scores_formset.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
421      @context
422      @cached_property
423      def scores_formset(self):
424          formset_class = inlineformset_factory(
425              Event,
426              ReviewScoreCategory,
427              form=ReviewScoreCategoryForm,
428              formset=I18nEventFormSet,
429              can_delete=True,
430              extra=0,
431          )
432          return formset_class(
433              self.request.POST if self.request.method == "POST" else None,
434              queryset=ReviewScoreCategory.objects.filter(event=self.request.event)
435              .select_related("event")
436              .prefetch_related("scores"),
437              event=self.request.event,
438              prefix="scores",
439          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L424–432: formset_class = inlineformset… … return formset_class("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `self.request.method == "POST"` (L433) | biểu thức ba ngôi | Đúng: U372-WB-02 | Sai: U372-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U372-WB-01 | method='GET' | assert result == "formset-instance"; assert captured["filter"] == {"event": event}; assert captured["select_related"] == ("event",); … (+2 assert) | self.request.method == "POST" = Sai | Pass |
| U372-WB-02 | method='POST' | assert result == "formset-instance"; assert captured["filter"] == {"event": event}; assert captured["select_related"] == ("event",); … (+2 assert) | self.request.method == "POST" = Đúng | Pass |

Test tương ứng (pytest node id):

- U372-WB-01: `Unit/bo_test_c2/test_U372_EventReviewSettings_scores_formset.py::test_event_review_settings_scores_formset[GET]`
- U372-WB-02: `Unit/bo_test_c2/test_U372_EventReviewSettings_scores_formset.py::test_event_review_settings_scores_formset[POST]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
