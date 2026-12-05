# U260 · `QuestionViewSet.icon`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/views/question.py`](../../../../src/pretalx/api/views/question.py) dòng 138–146 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U260_QuestionViewSet_icon.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U260_QuestionViewSet_icon.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
135      @action(
136          detail=True, methods=["get"], permission_classes=[AllowAny], url_path="icon"
137      )
138      def icon(self, request, *args, **kwargs):
139          """
140          Returns the icon for this question as an SVG image if the question has an icon.
141          """
142          question = self.get_object()
143          if not question.show_icon or question.icon not in PLATFORM_ICONS:
144              return HttpResponse(status=404)
145  
146          return HttpResponse(PLATFORM_ICONS[question.icon], content_type="image/svg+xml")
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L142–143: if not question.show_icon or question.icon not in PLATFORM_…"}
  B2["L144: return HttpResponse(status=404)"]
  B3["L146: return HttpResponse(PLATFORM_ICONS[question.icon], content_…"]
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
| 1 | L143→L144 (Đúng) | U260-WB-01 |
| 2 | L143→L146 (Sai) | U260-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U260-WB-01 | show_icon=False; icon='bsky' | assert response.status_code == 404 | L143→L144 (Đúng) | Pass |
| U260-WB-02 | Kịch bản dựng trong test: question icon returns svg for known icon | assert response.status_code == 200; assert response["Content-Type"] == "image/svg+xml"; assert response.content.decode() == question_views.PLATFORM_ICONS[icon_name] | L143→L146 (Sai) | Pass |

Test tương ứng (pytest node id):

- U260-WB-01: `Unit/bo_test_c2/test_U260_QuestionViewSet_icon.py::test_question_icon_returns_404_when_hidden_or_unknown[False-bsky]`
- U260-WB-02: `Unit/bo_test_c2/test_U260_QuestionViewSet_icon.py::test_question_icon_returns_svg_for_known_icon`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
