# U297 · `SubmissionSpeakersReorder.post`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/submission.py`](../../../../src/pretalx/orga/views/submission.py) dòng 421–431 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 6 nút, E = 6 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 6 − 6 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U297_SubmissionSpeakersReorder_post.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U297_SubmissionSpeakersReorder_post.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
420      @transaction.atomic
421      def post(self, request, *args, **kwargs):
422          order = request.POST.get("order", "")
423          if not order:
424              return HttpResponse(status=400)
425          try:
426              reorder_speakers(
427                  self.object, role_ids=order.split(","), person=request.user, orga=True
428              )
429          except ValueError:
430              return HttpResponse(status=400)
431          return HttpResponse(status=204)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L422–423: if not order"}
  B2["L424: return HttpResponse(status=400)"]
  B3["L425–431: try: … return HttpResponse(status=20…"]
  B4["L429–430: except ValueError: … return HttpResponse(status=40…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L423→L424 (Đúng) | U297-WB-01 |
| 2 | L423→L425 (Sai) | U297-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U297-WB-01 | Kịch bản dựng trong test: submission speakers reorder post empty order | assert response.status_code == 400 | L423→L424 (Đúng) | Pass |
| U297-WB-02 | Kịch bản dựng trong test: submission speakers reorder post success | assert response.status_code == 204; assert calls == [ ( view.object, {"role_ids": ["2", "1"], "person": request.user, "orga": True}, ) ] | L423→L425 (Sai) | Pass |

Test tương ứng (pytest node id):

- U297-WB-01: `Unit/bo_test_c2/test_U297_SubmissionSpeakersReorder_post.py::test_submission_speakers_reorder_post_empty_order`
- U297-WB-02: `Unit/bo_test_c2/test_U297_SubmissionSpeakersReorder_post.py::test_submission_speakers_reorder_post_success`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
