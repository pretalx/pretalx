# U169 · `QuestionView.get_context_data`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/cfp.py`](../../../../src/pretalx/orga/views/cfp.py) dòng 383–413 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 12 nút, E = 16 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 16 − 12 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 4 |
| File test | [`test_U169_QuestionView_get_context_data.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U169_QuestionView_get_context_data.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
383      def get_context_data(self, **kwargs):
384          result = super().get_context_data(**kwargs)
385  
386          if "form" in result:
387              result["formset"] = self.formset
388  
389          if self.action == "list":
390              result["tablist"] = {
391                  slug: QUESTION_TARGET_LABELS[slug] for slug in self.list_target_slugs
392              }
393              result["tables"] = self.target_tables
394              if self.has_create_permission:
395                  result["create_url"] = self.get_create_url()
396  
397          if not self.object:
398              return result
399  
400          talks, speakers = self.question_scope
401          result.update(
402              question_answer_summary(
403                  question=self.object, talks=talks, speakers=speakers
404              )
405          )
406          result["grouped_answers_json"] = json.dumps(
407              list(result["grouped_answers"]), cls=I18nStrJSONEncoder
408          )
409          if self.action == "detail":
410              result["base_search_url"] = self.base_search_url
411              result["filterset"] = self.filterset
412              result["filter_table_name"] = self.filter_table_name
413          return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L384–386: if 'form' in result"}
  B2["L387: result[#quot;formset#quot;] = self.formset"]
  B3{"L389: if self.action == 'list'"}
  B4{"L390–394: if self.has_create_permission"}
  B5["L395: result[#quot;create_url#quot;] = self.get_create_url()"]
  B6{"L397: if not self.object"}
  B7["L398: return result"]
  B8{"L400–409: if self.action == 'detail'"}
  B9["L410–412: result[#quot;base_search_url#… … result[#quot;filter_table_nam…"]
  B10["L413: return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B6
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> B6
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> EXIT
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B10
  B10 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L386→L387 (Đúng) | U169-WB-03, U169-WB-02 |
| 2 | L386→L389 (Sai) | U169-WB-01, U169-WB-04 |
| 3 | L389→L390 (Đúng) | U169-WB-03, U169-WB-02 |
| 4 | L389→L397 (Sai) | U169-WB-01, U169-WB-04 |
| 5 | L394→L395 (Đúng) | U169-WB-03 |
| 6 | L394→L397 (Sai) | U169-WB-02 |
| 7 | L397→L398 (Đúng) | U169-WB-03, U169-WB-02 |
| 8 | L397→L400 (Sai) | U169-WB-01, U169-WB-04 |
| 9 | L409→L410 (Đúng) | U169-WB-01 |
| 10 | L409→L413 (Sai) | U169-WB-04 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U169-WB-01 | Kịch bản dựng trong test: question view get context data detail with object | assert json.loads(ctx["grouped_answers_json"]) == [{"answer": "Yes", "count": 2}]; assert ctx["base_search_url"] == "/search/"; assert ctx["filterset"] == "flt"; … (+1 assert) | L386→L389 (Sai); L389→L397 (Sai); L397→L400 (Sai); L409→L410 (Đúng) | Pass |
| U169-WB-02 | has_create_permission=False | assert ctx["formset"] == "fs"; assert slug in ctx["tablist"]; assert ctx["tables"] == {slug: "tbl"}; … (+3 assert) | L386→L387 (Đúng); L389→L390 (Đúng); L394→L397 (Sai); L397→L398 (Đúng) | Pass |
| U169-WB-03 | has_create_permission=True | assert ctx["formset"] == "fs"; assert slug in ctx["tablist"]; assert ctx["tables"] == {slug: "tbl"}; … (+3 assert) | L386→L387 (Đúng); L389→L390 (Đúng); L394→L395 (Đúng); L397→L398 (Đúng) | Pass |
| U169-WB-04 | Kịch bản dựng trong test: question view get context data update with object non detail | assert ctx["grouped_answers_json"] == "[]"; assert "base_search_url" not in ctx | L386→L389 (Sai); L389→L397 (Sai); L397→L400 (Sai); L409→L413 (Sai) | Pass |

Test tương ứng (pytest node id):

- U169-WB-01: `Unit/bo_test_c2/test_U169_QuestionView_get_context_data.py::test_question_view_get_context_data_detail_with_object`
- U169-WB-02: `Unit/bo_test_c2/test_U169_QuestionView_get_context_data.py::test_question_view_get_context_data_list_without_object[False]`
- U169-WB-03: `Unit/bo_test_c2/test_U169_QuestionView_get_context_data.py::test_question_view_get_context_data_list_without_object[True]`
- U169-WB-04: `Unit/bo_test_c2/test_U169_QuestionView_get_context_data.py::test_question_view_get_context_data_update_with_object_non_detail`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
