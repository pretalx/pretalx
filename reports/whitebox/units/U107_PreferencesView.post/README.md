# U107 · `PreferencesView.post`

**Đã phủ đủ C2: 14/14 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/person.py`](../../../../src/pretalx/orga/views/person.py) dòng 185–235 |
| Độ phức tạp Radon (CC) | 10 |
| CFG | N = 19 nút, E = 25 cạnh |
| V(G) = số quyết định + 1 | 7 + 1 = 8 (= E − N + 2 = 25 − 19 + 2) |
| Nhánh C2 | 14/14 |
| Số test case | 5 |
| File test | [`test_U107_PreferencesView_post.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U107_PreferencesView_post.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
185      def post(self, request, *args, **kwargs):
186          try:
187              data = json.loads(request.body)
188              table_name = data.get("table_name")
189              reset = data.get("reset", False)
190  
191              if not table_name:
192                  return JsonResponse({"error": "table_name is required"}, status=400)
193  
194              preferences = request.user.get_event_preferences(request.event)
195  
196              if reset:
197                  preferences.clear(f"tables.{table_name}.columns", commit=False)
198                  preferences.clear(f"tables.{table_name}.ordering", commit=True)
199              else:
200                  columns = data.get("columns")
201                  ordering = data.get("ordering")
202  
203                  if columns is not None:
204                      if not isinstance(columns, list):
205                          return JsonResponse(
206                              {"error": "columns must be a list"}, status=400
207                          )
208                      preferences.set(
209                          f"tables.{table_name}.columns", columns, commit=False
210                      )
211  
212                  if ordering is not None:
213                      if not isinstance(ordering, list):
214                          return JsonResponse(
215                              {"error": "ordering must be a list"}, status=400
216                          )
217                      if ordering:
218                          preferences.set(
219                              f"tables.{table_name}.ordering", ordering, commit=False
220                          )
221                      else:
222                          preferences.clear(f"tables.{table_name}.ordering", commit=False)
223  
224                  preferences.save()
225  
226              return JsonResponse({"success": True})
227  
228          except json.JSONDecodeError:
229              return JsonResponse({"error": "Invalid JSON"}, status=400)
230          except (
231              ValueError,
232              KeyError,
233              AttributeError,
234          ) as e:  # pragma: no cover – defensive; preferences model validates inputs before this point
235              return JsonResponse({"error": str(e)}, status=500)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L186–191: if not table_name"}
  B2["L192: return JsonResponse({#quot;error#quot;: #quot;table_name is required#quot;}, st…"]
  B3{"L194–196: if reset"}
  B4["L197–198: preferences.clear(f#quot;tabl… … preferences.clear(f#quot;tabl…"]
  B5{"L200–203: if columns is not None"}
  B6{"L204: if not isinstance(columns, list)"}
  B7["L205: return JsonResponse("]
  B8["L208: preferences.set("]
  B9{"L212: if ordering is not None"}
  B10{"L213: if not isinstance(ordering, list)"}
  B11["L214: return JsonResponse("]
  B12{"L217: if ordering"}
  B13["L218: preferences.set("]
  B14["L222: preferences.clear(f#quot;tables.{table_name}.ordering#quot;, commit=F…"]
  B15["L224: preferences.save()"]
  B16["L226: return JsonResponse({#quot;success#quot;: True})"]
  B17["L228–229: except json.JSONDecodeError: … return JsonResponse({#quot;er…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B16
  B5 -- Đúng --> B6
  B5 -- Sai --> B9
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> EXIT
  B8 --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> B15
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> EXIT
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B15
  B14 --> B15
  B15 --> B16
  B16 --> EXIT
  B17 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L191→L192 (Đúng) | U107-WB-04 |
| 2 | L191→L194 (Sai) | U107-WB-02, U107-WB-03, U107-WB-05, U107-WB-01 |
| 3 | L196→L197 (Đúng) | U107-WB-05 |
| 4 | L196→L200 (Sai) | U107-WB-02, U107-WB-03, U107-WB-01 |
| 5 | L203→L204 (Đúng) | U107-WB-02, U107-WB-03 |
| 6 | L203→L212 (Sai) | U107-WB-03, U107-WB-01 |
| 7 | L204→L205 (Đúng) | U107-WB-03 |
| 8 | L204→L208 (Sai) | U107-WB-02 |
| 9 | L212→L213 (Đúng) | U107-WB-02, U107-WB-03, U107-WB-01 |
| 10 | L212→L224 (Sai) | U107-WB-01 |
| 11 | L213→L214 (Đúng) | U107-WB-03 |
| 12 | L213→L217 (Sai) | U107-WB-02, U107-WB-01 |
| 13 | L217→L218 (Đúng) | U107-WB-02 |
| 14 | L217→L222 (Sai) | U107-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U107-WB-01 | Kịch bản dựng trong test: preferences view post clears empty ordering or skips none | assert resp1.status_code == 200; assert prefs1.ops == [("clear", "tables.t.ordering", False), ("save",)]; assert resp2.status_code == 200; … (+1 assert) | L191→L194 (Sai); L196→L200 (Sai); L203→L212 (Sai); L212→L213 (Đúng); L212→L224 (Sai); L213→L217 (Sai); L217→L222 (Sai) | Pass |
| U107-WB-02 | Kịch bản dựng trong test: preferences view post sets columns and ordering | assert resp.status_code == 200; assert prefs.ops == [ ("set", "tables.t.columns", ["a", "b"], False), ("set", "tables.t.ordering", ["-date"], False), ("save",), ] | L191→L194 (Sai); L196→L200 (Sai); L203→L204 (Đúng); L204→L208 (Sai); L212→L213 (Đúng); L213→L217 (Sai); L217→L218 (Đúng) | Pass |
| U107-WB-03 | Kịch bản dựng trong test: preferences view post validates columns and ordering types | assert resp1.status_code == 400; assert json.loads(resp1.content) == {"error": "columns must be a list"}; assert resp2.status_code == 400; … (+1 assert) | L191→L194 (Sai); L196→L200 (Sai); L203→L204 (Đúng); L203→L212 (Sai); L204→L205 (Đúng); L212→L213 (Đúng); L213→L214 (Đúng) | Pass |
| U107-WB-04 | Kịch bản dựng trong test: preferences view post requires table name | assert resp.status_code == 400; assert json.loads(resp.content) == {"error": "table_name is required"} | L191→L192 (Đúng) | Pass |
| U107-WB-05 | Kịch bản dựng trong test: preferences view post reset | assert resp.status_code == 200; assert json.loads(resp.content) == {"success": True}; assert prefs.ops == [ ("clear", "tables.submissions.columns", False), ("clear", "tables.submissions.ordering", True), ] | L191→L194 (Sai); L196→L197 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U107-WB-01: `Unit/bo_test_c2/test_U107_PreferencesView_post.py::test_preferences_view_post_clears_empty_ordering_or_skips_none`
- U107-WB-02: `Unit/bo_test_c2/test_U107_PreferencesView_post.py::test_preferences_view_post_sets_columns_and_ordering`
- U107-WB-03: `Unit/bo_test_c2/test_U107_PreferencesView_post.py::test_preferences_view_post_validates_columns_and_ordering_types`
- U107-WB-04: `Unit/bo_test_c2/test_U107_PreferencesView_post.py::test_preferences_view_post_requires_table_name`
- U107-WB-05: `Unit/bo_test_c2/test_U107_PreferencesView_post.py::test_preferences_view_post_reset`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
