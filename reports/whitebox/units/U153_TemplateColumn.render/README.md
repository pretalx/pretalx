# U153 · `TemplateColumn.render`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/columns.py`](../../../../src/pretalx/common/tables/columns.py) dòng 174–216 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 14 nút, E = 18 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 18 − 14 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 2 |
| File test | [`test_U153_TemplateColumn_render.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U153_TemplateColumn_render.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
174      def render(self, record, table, value, bound_column, **kwargs):
175          # We can’t call super() here, because there is no way to inject
176          # extra context into TemplateColumn.
177          # So instead we’re adding our own extra context here and then
178          # proceed with the vendored TemplateColumn.render() method
179          context = getattr(table, "context", None) or {}
180          context["table"] = table
181          if not isinstance(context, Context):
182              context = Context(context)
183          for key, context_value in self.template_context.items():
184              if callable(context_value):
185                  context[key] = context_value(record, table)
186              else:
187                  context[key] = context_value
188          context[self.context_object_name] = record
189  
190          additional_context = {
191              "default": bound_column.default,
192              "column": bound_column,
193              "record": record,
194              "value": value,
195              "row_counter": kwargs["bound_row"].row_counter,
196          }
197          additional_context.update(self.extra_context)
198          with context.update(additional_context):
199              # Cells always escape, whatever the surrounding page does.
200              outer_autoescape = context.autoescape
201              context.autoescape = True
202              try:
203                  if self.template_code:
204                      result = Template(self.template_code).render(context)
205                  else:
206                      # Render into the context we already have instead of
207                      # passing request=, which builds a fresh RequestContext
208                      # and runs every context processor once per cell.
209                      result = _cached_template(self.template_name).template.render(
210                          context
211                      )
212              finally:
213                  context.autoescape = outer_autoescape
214              if not result.strip():
215                  return self.placeholder
216              return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L179–181: if not isinstance(context, Context)"}
  B2["L182: context = Context(context)"]
  B3{"L183: for (key, context_value) in self.template_context.items()"}
  B4{"L184: if callable(context_value)"}
  B5["L185: context[key] = context_value(record, table)"]
  B6["L187: context[key] = context_value"]
  B7{"L188–203: if self.template_code"}
  B8["L204: result = Template(self.template_code).render(context)"]
  B9["L209: result = _cached_template(self.template_name).template.rend…"]
  B10{"L213–214: if not result.strip()"}
  B11["L215: return self.placeholder"]
  B12["L216: return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- lặp --> B4
  B3 -- thoát vòng lặp --> B7
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> B3
  B6 --> B3
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B10
  B9 --> B10
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> EXIT
  B12 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L181→L182 (Đúng) | U153-WB-01 |
| 2 | L181→L183 (Sai) | U153-WB-02 |
| 3 | L183→L184 (lặp) | U153-WB-01 |
| 4 | L183→L188 (thoát vòng lặp) | U153-WB-01, U153-WB-02 |
| 5 | L184→L185 (Đúng) | U153-WB-01 |
| 6 | L184→L187 (Sai) | U153-WB-01 |
| 7 | L203→L204 (Đúng) | U153-WB-01 |
| 8 | L203→L209 (Sai) | U153-WB-02 |
| 9 | L214→L215 (Đúng) | U153-WB-02 |
| 10 | L214→L216 (Sai) | U153-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U153-WB-01 | Kịch bản dựng trong test: template column render inline template with dict context and callable | assert rendered == "hi-Alice:T-Alice-V-3" | L181→L182 (Đúng); L183→L184 (lặp); L183→L188 (thoát vòng lặp); L184→L185 (Đúng); L184→L187 (Sai); L203→L204 (Đúng); L214→L216 (Sai) | Pass |
| U153-WB-02 | Kịch bản dựng trong test: template column render cached template and empty placeholder | assert rendered == "EMPTY"; assert ctx.autoescape is False | L181→L183 (Sai); L183→L188 (thoát vòng lặp); L203→L209 (Sai); L214→L215 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U153-WB-01: `Unit/bo_test_c2/test_U153_TemplateColumn_render.py::test_template_column_render_inline_template_with_dict_context_and_callable`
- U153-WB-02: `Unit/bo_test_c2/test_U153_TemplateColumn_render.py::test_template_column_render_cached_template_and_empty_placeholder`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
