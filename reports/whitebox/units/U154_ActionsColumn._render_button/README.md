# U154 · `ActionsColumn._render_button`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/columns.py`](../../../../src/pretalx/common/tables/columns.py) dòng 330–354 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 14 nút, E = 18 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 18 − 14 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 1 |
| File test | [`test_U154_ActionsColumn__render_button.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U154_ActionsColumn__render_button.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
330      def _render_button(self, action, record, url, label):
331          extra_class, extra_attrs = self._get_attrs(action, record)
332          if label:
333              css_class = f"btn btn-sm btn-{action['color']}{extra_class}"
334          else:
335              css_class = f"table-action{extra_class}"
336          title = action.get("title")
337          title_attrs = ""
338          if title:
339              title = escape(title)
340              if label:
341                  title_attrs = f' title="{title}"'
342              else:
343                  title_attrs = (
344                      f' aria-label="{title}" data-toggle="tooltip"'
345                      f' data-tooltip="{title}" data-placement="left"'
346                  )
347          inner = get_icon(action["icon"]) if action.get("icon") else ""
348          if label:
349              inner += escape(label)
350          # extra_attrs is column configuration, so it doesn't need escaping
351          attrs = f'class="{escape(css_class)}"{title_attrs}{extra_attrs}'
352          if url is None:
353              return f'<button type="button" {attrs}>{inner}</button>'
354          return f'<a href="{escape(url)}" {attrs}>{inner}</a>'
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L331–332: if label"}
  B2["L333: css_class = f#quot;btn btn-sm btn-{action['color']}{extra_class}#quot;"]
  B3["L335: css_class = f#quot;table-action{extra_class}#quot;"]
  B4{"L336–338: if title"}
  B5{"L339–340: if label"}
  B6["L341: title_attrs = f' title=#quot;{title}#quot;'"]
  B7["L343: title_attrs = ("]
  B8{"L347–348: if label"}
  B9["L349: inner += escape(label)"]
  B10{"L351–352: if url is None"}
  B11["L353: return f'#lt;button type=#quot;button#quot; {attrs}#gt;{inner}#lt;/button#gt;'"]
  B12["L354: return f'#lt;a href=#quot;{escape(url)}#quot; {attrs}#gt;{inner}#lt;/a#gt;'"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B4
  B3 --> B4
  B4 -- Đúng --> B5
  B4 -- Sai --> B8
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B8
  B7 --> B8
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B10
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> EXIT
  B12 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L332→L333 (Đúng) | U154-WB-01 |
| 2 | L332→L335 (Sai) | U154-WB-01 |
| 3 | L338→L339 (Đúng) | U154-WB-01 |
| 4 | L338→L347 (Sai) | U154-WB-01 |
| 5 | L340→L341 (Đúng) | U154-WB-01 |
| 6 | L340→L343 (Sai) | U154-WB-01 |
| 7 | L348→L349 (Đúng) | U154-WB-01 |
| 8 | L348→L351 (Sai) | U154-WB-01 |
| 9 | L352→L353 (Đúng) | U154-WB-01 |
| 10 | L352→L354 (Sai) | U154-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U154-WB-01 | Kịch bản dựng trong test: actions column render button variants | assert '<button type="button" class="btn btn-sm btn-primary"' in btn_full; assert 'title="Edit &lt;item&gt;"' in btn_full; assert '<i class="fa fa-pencil"></i>Edit &amp; Save</button>' in btn_full; … (+5 assert) | L332→L333 (Đúng); L332→L335 (Sai); L338→L339 (Đúng); L338→L347 (Sai); L340→L341 (Đúng); L340→L343 (Sai); L348→L349 (Đúng); L348→L351 (Sai); L352→L353 (Đúng); L352→L354 (Sai) | Pass |

Test tương ứng (pytest node id):

- U154-WB-01: `Unit/bo_test_c2/test_U154_ActionsColumn__render_button.py::test_actions_column_render_button_variants`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
