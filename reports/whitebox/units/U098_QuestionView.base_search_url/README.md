# U098 · `QuestionView.base_search_url`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/cfp.py`](../../../../src/pretalx/orga/views/cfp.py) dòng 362–381 |
| Độ phức tạp Radon (CC) | 11 |
| CFG | N = 15 nút, E = 20 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (= E − N + 2 = 20 − 15 + 2) |
| Nhánh C2 | 12/12 |
| Số test case | 5 |
| File test | [`test_U098_QuestionView_base_search_url.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U098_QuestionView_base_search_url.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
361      @cached_property
362      def base_search_url(self):
363          if not self.object or self.object.target == "reviewer":
364              return
365          role = self.request.GET.get("role") or ""
366          track = self.request.GET.get("track") or ""
367          submission_type = self.request.GET.get("submission_type") or ""
368          if self.object.target == "submission":
369              url = self.request.event.orga_urls.submissions + "?"
370              match role:
371                  case "accepted":
372                      url = f"{url}state=accepted&state=confirmed&"
373                  case "confirmed":
374                      url = f"{url}state=confirmed&"
375              if track:
376                  url = f"{url}track={track}&"
377              if submission_type:
378                  url = f"{url}submission_type={submission_type}&"
379          else:
380              url = self.request.event.orga_urls.speakers + "?"
381          return f"{url}question_{self.object.id}="
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L363: if not self.object or self.object.target == 'reviewer'"}
  B2["L364: return"]
  B3{"L365–368: if self.object.target == 'submission'"}
  B4{"L369–371: case 'accepted'"}
  B5["L372: url = f#quot;{url}state=accepted&state=confirmed&#quot;"]
  B6{"L373: case 'confirmed'"}
  B7["L374: url = f#quot;{url}state=confirmed&#quot;"]
  B8{"L375: if track"}
  B9["L376: url = f#quot;{url}track={track}&#quot;"]
  B10{"L377: if submission_type"}
  B11["L378: url = f#quot;{url}submission_type={submission_type}&#quot;"]
  B12["L380: url = self.request.event.orga_urls.speakers + #quot;?#quot;"]
  B13["L381: return f#quot;{url}question_{self.object.id}=#quot;"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B12
  B4 -- khớp --> B5
  B4 -- không khớp --> B6
  B5 --> B8
  B6 -- khớp --> B7
  B6 -- không khớp --> B8
  B7 --> B8
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B10
  B10 -- Đúng --> B11
  B10 -- Sai --> B13
  B11 --> B13
  B12 --> B13
  B13 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L363→L364 (Đúng) | U098-WB-03 |
| 2 | L363→L365 (Sai) | U098-WB-04, U098-WB-01, U098-WB-02, U098-WB-05 |
| 3 | L368→L369 (Đúng) | U098-WB-04, U098-WB-01, U098-WB-02 |
| 4 | L368→L380 (Sai) | U098-WB-05 |
| 5 | L371→L372 (khớp) | U098-WB-02 |
| 6 | L371→L373 (không khớp) | U098-WB-04, U098-WB-01 |
| 7 | L373→L374 (khớp) | U098-WB-01 |
| 8 | L373→L375 (không khớp) | U098-WB-04 |
| 9 | L375→L376 (Đúng) | U098-WB-02 |
| 10 | L375→L377 (Sai) | U098-WB-04, U098-WB-01 |
| 11 | L377→L378 (Đúng) | U098-WB-02 |
| 12 | L377→L381 (Sai) | U098-WB-04, U098-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U098-WB-01 | obj=namespace(id=5, target='submission'); query={'role': 'confirmed'} | expected='/orga/subs/?state=confirmed&question_5=' ¦ assert view.base_search_url == expected | L363→L365 (Sai); L368→L369 (Đúng); L371→L373 (không khớp); L373→L374 (khớp); L375→L377 (Sai); L377→L381 (Sai) | Pass |
| U098-WB-02 | obj=namespace(id=5, target='submission'); query={'role': 'accepted', 'track': '2', 'submission_type': '3'} | expected='/orga/subs/?state=accepted&state=confirmed&track=2&submission_type=3&question_… ¦ assert view.base_search_url == expected | L363→L365 (Sai); L368→L369 (Đúng); L371→L372 (khớp); L375→L376 (Đúng); L377→L378 (Đúng) | Pass |
| U098-WB-03 | obj=None; query={} | expected=None ¦ assert view.base_search_url == expected | L363→L364 (Đúng) | Pass |
| U098-WB-04 | obj=namespace(id=5, target='submission'); query={} | expected='/orga/subs/?question_5=' ¦ assert view.base_search_url == expected | L363→L365 (Sai); L368→L369 (Đúng); L371→L373 (không khớp); L373→L375 (không khớp); L375→L377 (Sai); L377→L381 (Sai) | Pass |
| U098-WB-05 | obj=namespace(id=7, target='speaker'); query={} | expected='/orga/speakers/?question_7=' ¦ assert view.base_search_url == expected | L363→L365 (Sai); L368→L380 (Sai) | Pass |

Test tương ứng (pytest node id):

- U098-WB-01: `Unit/bo_test_c2/test_U098_QuestionView_base_search_url.py::test_question_view_base_search_url[obj3-query3-/orga/subs/?state=confirmed&question_5=]`
- U098-WB-02: `Unit/bo_test_c2/test_U098_QuestionView_base_search_url.py::test_question_view_base_search_url[obj2-query2-/orga/subs/?state=accepted&state=confirmed&track=2&submission_type=3&question_5=]`
- U098-WB-03: `Unit/bo_test_c2/test_U098_QuestionView_base_search_url.py::test_question_view_base_search_url[None-query0-None]`
- U098-WB-04: `Unit/bo_test_c2/test_U098_QuestionView_base_search_url.py::test_question_view_base_search_url[obj4-query4-/orga/subs/?question_5=]`
- U098-WB-05: `Unit/bo_test_c2/test_U098_QuestionView_base_search_url.py::test_question_view_base_search_url[obj5-query5-/orga/speakers/?question_7=]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
