# U114 · `generic_event_prefetch`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/domain/queries/log.py`](../../../../src/pretalx/common/domain/queries/log.py) dòng 14–45 |
| Độ phức tạp Radon (CC) | 9 |
| CFG | N = 8 nút, E = 9 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 9 − 8 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 1 |
| File test | [`test_U114_generic_event_prefetch.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U114_generic_event_prefetch.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
14  def generic_event_prefetch():
15      qualifying_paths = {
16          "event": (Event, "event__cfp"),
17          "submission": (Submission, "submission__event__cfp"),
18          "question": (Question, "question__event__cfp"),
19      }
20      supplementary_paths = {"user": (User, "user")}
21  
22      models = []
23      querysets = []
24      for model in apps.get_models():
25          targets = {
26              field.name: field.related_model
27              for field in model._meta.fields
28              if field.is_relation
29          }
30          paths = [
31              path
32              for name, (target, path) in qualifying_paths.items()
33              if targets.get(name) is target
34          ]
35          if not paths:
36              continue
37          paths += [
38              path
39              for name, (target, path) in supplementary_paths.items()
40              if targets.get(name) is target
41          ]
42          models.append(model)
43          querysets.append(model._base_manager.select_related(*paths))
44      ContentType.objects.get_for_models(*models)
45      return GenericPrefetch("content_object", querysets)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L15–23: qualifying_paths = { … querysets = []"]
  B2{"L24: for model in apps.get_models()"}
  B3{"L25–35: if not paths"}
  B4["L36: continue"]
  B5["L37–43: paths += [ … querysets.append(model._base_…"]
  B6["L44–45: ContentType.objects.get_for_m… … return GenericPrefetch(#quot;…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B6
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B2
  B5 --> B2
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L24→L25 (lặp) | U114-WB-01 |
| 2 | L24→L44 (thoát vòng lặp) | U114-WB-01 |
| 3 | L35→L36 (Đúng) | U114-WB-01 |
| 4 | L35→L37 (Sai) | U114-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U114-WB-01 | Kịch bản dựng trong test: collects qualifying and supplementary paths | assert ct_calls == [(event_only_model, submission_and_user_model, question_model)]; assert result == ( "PREFETCH", "content_object", [ "QS(EventOnly:event__cfp)", "QS(SubmissionUser:submission__event__cfp,user)", "QS(QuestionItem:question__event__cfp)", ], ); assert prefetch_calls[0][0] == "content… | L24→L25 (lặp); L24→L44 (thoát vòng lặp); L35→L36 (Đúng); L35→L37 (Sai) | Pass |

Test tương ứng (pytest node id):

- U114-WB-01: `Unit/bo_test_c2/test_U114_generic_event_prefetch.py::test_generic_event_prefetch_collects_qualifying_and_supplementary_paths`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
