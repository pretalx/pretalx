# U258 · `AnswerCreateSerializer.__init__`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/serializers/question.py`](../../../../src/pretalx/api/serializers/question.py) dòng 338–353 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U258_AnswerCreateSerializer___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U258_AnswerCreateSerializer___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
338      def __init__(self, *args, **kwargs):
339          super().__init__(*args, **kwargs)
340          request = self.context.get("request")
341          if not request or not getattr(request, "event", None):
342              return
343          self.fields["question"].queryset = questions_for_user(
344              request.event, request.user
345          )
346          self.fields["submission"].queryset = request.event.submissions.all()
347          self.fields["person"].queryset = submitters_for_event(
348              request.event, include_bare=True
349          )
350          self.fields["review"].queryset = request.event.reviews.all()
351          self.fields["options"].child_relation.queryset = AnswerOption.objects.filter(
352              question__event=request.event
353          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L339–341: if not request or not getattr(request, 'event', None)"}
  B2["L342: return"]
  B3["L343–351: self.fields[#quot;question#qu… … self.fields[#quot;options#quo…"]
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
| 1 | L341→L342 (Đúng) | U258-WB-02 |
| 2 | L341→L343 (Sai) | U258-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U258-WB-01 | Kịch bản dựng trong test: answer create serializer init populates querysets with event | assert serializer.fields["question"].queryset == ["q1"]; assert serializer.fields["submission"].queryset == ["sub1"]; assert serializer.fields["person"].queryset == ["spk1"]; … (+2 assert) | L341→L343 (Sai) | Pass |
| U258-WB-02 | context={} | assert list(serializer.fields["question"].queryset) == []; assert list(serializer.fields["submission"].queryset) == [] | L341→L342 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U258-WB-01: `Unit/bo_test_c2/test_U258_AnswerCreateSerializer___init.py::test_answer_create_serializer_init_populates_querysets_with_event`
- U258-WB-02: `Unit/bo_test_c2/test_U258_AnswerCreateSerializer___init.py::test_answer_create_serializer_init_returns_early_without_event[context0]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
