# U047 · `ActionsColumn.render`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/columns.py`](../../../../src/pretalx/common/tables/columns.py) dòng 376–418 |
| Độ phức tạp Radon (CC) | 15 |
| CFG | N = 15 nút, E = 18 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (đồ thị có P = 1 thành phần rời: E − N + 2P = 5) |
| Nhánh C2 | 12/12 |
| Số test case | 3 |
| File test | [`test_common_tables_columns_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_tables_columns_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
376      def render(self, record, table, **kwargs):
377          if not self.actions or not getattr(record, "pk", None):
378              return ""
379  
380          request = getattr(table, "context", {}).get("request")
381          user = getattr(table, "user", None) or getattr(request, "user", None)
382  
383          buttons = ""
384          menu_items = ""
385          danger_items = ""
386          for action in self._visible_actions(record, table, user):
387              url = self._get_url(action, record, request)
388              label = action.get("label")
389              if action.get("destructive"):
390                  danger_items += self._render_menu_item(
391                      action, record, url, label or action.get("title")
392                  )
393                  continue
394              if action.get("as_button", True):
395                  buttons += self._render_button(action, record, url, label)
396              if action.get("in_menu", True) and (text := action.get("title") or label):
397                  menu_items += self._render_menu_item(action, record, url, text)
398  
399          menu = ""
400          if menu_items or danger_items:
401              divider = "<hr>" if menu_items and danger_items else ""
402              menu = self.render_component(
403                  "common/ui/dropdown_menu.html",
404                  {
405                      "align": "sw",
406                      "label": self.menu_label,
407                      "caret": "",
408                      "trigger_class": "table-action table-action-menu",
409                      "trigger": mark_safe(  # noqa: S308  -- static icon markup
410                          '<i class="fa fa-ellipsis-h"></i>'
411                      ),
412                      "children": mark_safe(  # noqa: S308  -- rendered by the entry component
413                          f"{menu_items}{divider}{danger_items}"
414                      ),
415                  },
416              )
417          html = f'<div class="action-column">{buttons}{menu}</div>'
418          return mark_safe(html)  # noqa: S308  -- built from escaped URLs and static markup
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L377: if not self.actions or not getattr(record, 'pk', None)"}
  B2["L378: return #quot;#quot;"]
  B3["L380–385: request = getattr(table, #quo… … danger_items = #quot;#quot;"]
  B4{"L386: for action in self._visible_actions(record, table, user)"}
  B5{"L387–389: if action.get('destructive')"}
  B6["L390–393: danger_items += self._render_… … continue"]
  B7{"L394: if action.get('as_button', True)"}
  B8["L395: buttons += self._render_button(action, record, url, label)"]
  B9{"L396: if action.get('in_menu', True) and (text := (action.get('ti…"}
  B10["L397: menu_items += self._render_menu_item(action, record, url, t…"]
  B11{"L399–400: if menu_items or danger_items"}
  B12["L401: divider = #quot;#lt;hr#gt;#quot; if menu_items and danger_items else #quot;#quot;"]
  B13["L417: html = f'#lt;div class=#quot;action-column#quot;#gt;{buttons}{menu}#lt;/div#gt;'"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> B4
  B4 -- lặp --> B5
  B4 -- thoát vòng lặp --> B11
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B4
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 -- Sai --> B4
  B9 -- Đúng --> B10
  B10 --> B4
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L377→L378 (Đúng) | U047-WB-02 |
| 2 | L377→L380 (Sai) | U047-WB-03, U047-WB-01 |
| 3 | L386→L387 (lặp) | U047-WB-01 |
| 4 | L386→L399 (thoát vòng lặp) | U047-WB-03, U047-WB-01 |
| 5 | L389→L390 (Đúng) | U047-WB-01 |
| 6 | L389→L394 (Sai) | U047-WB-01 |
| 7 | L394→L395 (Đúng) | U047-WB-01 |
| 8 | L394→L396 (Sai) | U047-WB-01 |
| 9 | L396→L386 (Sai) | U047-WB-01 |
| 10 | L396→L397 (Đúng) | U047-WB-01 |
| 11 | L400→L401 (Đúng) | U047-WB-01 |
| 12 | L400→L417 (Sai) | U047-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U047-WB-01 | Kịch bản dựng trong test: actions column render buttons menu and divider | assert '<a href="/edit/5" class="btn btn-sm btn-primary">Edit</a>' in html; assert "[menu:[item:Info]<hr>[item:Delete]]" in html; assert len(captured) == 3 | L377→L380 (Sai); L386→L387 (lặp); L386→L399 (thoát vòng lặp); L389→L390 (Đúng); L389→L394 (Sai); L394→L395 (Đúng); L394→L396 (Sai); L396→L386 (Sai); L396→L397 (Đúng); L400→L401 (Đúng) | Pass |
| U047-WB-02 | Kịch bản dựng trong test: actions column render empty and no pk | assert empty_col.render(SimpleNamespace(pk=1), SimpleNamespace()) == ""; assert col.render(SimpleNamespace(pk=None), SimpleNamespace()) == "" | L377→L378 (Đúng) | Pass |
| U047-WB-03 | Kịch bản dựng trong test: actions column render without menu items | assert html == '<div class="action-column"></div>' | L377→L380 (Sai); L386→L399 (thoát vòng lặp); L400→L417 (Sai) | Pass |

Test tương ứng (pytest node id):

- U047-WB-01: `Unit/whitebox/test_common_tables_columns_units.py::test_actions_column_render_buttons_menu_and_divider`
- U047-WB-02: `Unit/whitebox/test_common_tables_columns_units.py::test_actions_column_render_empty_and_no_pk`
- U047-WB-03: `Unit/whitebox/test_common_tables_columns_units.py::test_actions_column_render_without_menu_items`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
