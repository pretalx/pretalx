# U214 · `QuestionView.order_handler`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/cfp.py`](../../../../src/pretalx/orga/views/cfp.py) dòng 261–277 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 11 nút, E = 14 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 14 − 11 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 5 |
| File test | [`test_U214_QuestionView_order_handler.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U214_QuestionView_order_handler.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
261      def order_handler(self, request, *args, **kwargs):
262          if not self.has_update_permission:
263              return self.permission_denied()
264          slug = request.GET.get("target")
265          if slug not in self.list_target_slugs:
266              raise Http404
267          if order := request.POST.get("order"):
268              ordered_positions = parse_dragsort_order(order)
269              if ordered_positions is None:
270                  return HttpResponseBadRequest("Invalid order parameter")
271              reorder_questions(
272                  request.event,
273                  target=QuestionTarget.from_slug(slug),
274                  ordered_positions=ordered_positions,
275                  person=request.user,
276              )
277          return self.list(request, *args, **kwargs)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L262: if not self.has_update_permission"}
  B2["L263: return self.permission_denied()"]
  B3{"L264–265: if slug not in self.list_target_slugs"}
  B4["L266: raise Http404"]
  B5{"L267: if (order := request.POST.get('order'))"}
  B6{"L268–269: if ordered_positions is None"}
  B7["L270: return HttpResponseBadRequest(#quot;Invalid order parameter#quot;)"]
  B8["L271: reorder_questions("]
  B9["L277: return self.list(request, *args, **kwargs)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B9
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> EXIT
  B8 --> B9
  B9 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L262→L263 (Đúng) | U214-WB-03 |
| 2 | L262→L264 (Sai) | U214-WB-01, U214-WB-05, U214-WB-02, U214-WB-04 |
| 3 | L265→L266 (Đúng) | U214-WB-02 |
| 4 | L265→L267 (Sai) | U214-WB-01, U214-WB-05, U214-WB-04 |
| 5 | L267→L268 (Đúng) | U214-WB-01, U214-WB-04 |
| 6 | L267→L277 (Sai) | U214-WB-05 |
| 7 | L269→L270 (Đúng) | U214-WB-01 |
| 8 | L269→L271 (Sai) | U214-WB-04 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U214-WB-01 | Kịch bản dựng trong test: question view order handler invalid order returns 400 | assert response.status_code == 400; assert response.content == b"Invalid order parameter" | L262→L264 (Sai); L265→L267 (Sai); L267→L268 (Đúng); L269→L270 (Đúng) | Pass |
| U214-WB-02 | Kịch bản dựng trong test: question view order handler invalid target raises 404 | ném Http404 | L262→L264 (Sai); L265→L266 (Đúng) | Pass |
| U214-WB-03 | Kịch bản dựng trong test: question view order handler permission denied | assert view.order_handler(request) == "denied" | L262→L263 (Đúng) | Pass |
| U214-WB-04 | Kịch bản dựng trong test: question view order handler reorders and returns list | assert result == "list-response"; assert len(reordered) == 1; assert reordered[0][2] == [2, 1] | L262→L264 (Sai); L265→L267 (Sai); L267→L268 (Đúng); L269→L271 (Sai) | Pass |
| U214-WB-05 | Kịch bản dựng trong test: question view order handler without order returns list | assert view.order_handler(request) == "list-response" | L262→L264 (Sai); L265→L267 (Sai); L267→L277 (Sai) | Pass |

Test tương ứng (pytest node id):

- U214-WB-01: `Unit/bo_test_c2/test_U214_QuestionView_order_handler.py::test_question_view_order_handler_invalid_order_returns_400`
- U214-WB-02: `Unit/bo_test_c2/test_U214_QuestionView_order_handler.py::test_question_view_order_handler_invalid_target_raises_404`
- U214-WB-03: `Unit/bo_test_c2/test_U214_QuestionView_order_handler.py::test_question_view_order_handler_permission_denied`
- U214-WB-04: `Unit/bo_test_c2/test_U214_QuestionView_order_handler.py::test_question_view_order_handler_reorders_and_returns_list`
- U214-WB-05: `Unit/bo_test_c2/test_U214_QuestionView_order_handler.py::test_question_view_order_handler_without_order_returns_list`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
