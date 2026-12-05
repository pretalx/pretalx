# U022 · `resolve_log_changes`

**Đã phủ đủ C2: 28/28 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/log.py`](../../../../src/pretalx/common/log.py) dòng 193–251 |
| Độ phức tạp Radon (CC) | 19 |
| CFG | N = 32 nút, E = 45 cạnh |
| V(G) = số quyết định + 1 | 14 + 1 = 15 (= E − N + 2 = 45 − 32 + 2) |
| Nhánh C2 | 28/28 |
| Số test case | 2 |
| File test | [`test_U022_resolve_log_changes.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U022_resolve_log_changes.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
193  def resolve_log_changes(activitylog):
194      if not activitylog.data:
195          return None
196      raw_changes = activitylog.data.get("changes")
197      if not raw_changes:
198          return None
199      obj = activitylog.content_object
200      if not obj:
201          return None
202      result = {}
203      for key, value in raw_changes.items():
204          display = value.copy()
205          if not value.get("old") and not value.get("new"):
206              continue
207          if key.startswith("question-"):
208              question = None
209              if activitylog.event:
210                  question_pk = key.split("-", 1)[-1]
211                  question = activitylog.event.questions.filter(pk=question_pk).first()
212              if question:
213                  display["question"] = question
214                  display["label"] = question.question
215          elif form_field := settings_form_fields().get(type(obj), {}).get(key):
216              display["form_field"] = form_field
217              display["label"] = form_field.label
218              if key in ("locales", "content_locales"):
219                  locale_names = dict(obj.available_content_locales)
220                  display["choices"] = {
221                      code: get_locale_name(code, locale_names) for code in locale_names
222                  }
223          elif "." in key:
224              display["label"] = key.split(".")[-1].replace("_", " ").capitalize()
225          else:
226              try:
227                  field = obj.__class__._meta.get_field(key)
228                  display["field"] = field
229                  if isinstance(field, (ManyToOneRel, ManyToManyRel)):
230                      display["label"] = field.related_model._meta.verbose_name_plural
231                  else:
232                      display["label"] = field.verbose_name
233                  match field:
234                      case ForeignKey():
235                          display["old_display"] = resolve_foreign_key(
236                              field, value.get("old")
237                          )
238                          display["new_display"] = resolve_foreign_key(
239                              field, value.get("new")
240                          )
241                      case ManyToManyField():
242                          display["old_display"] = resolve_many_to_many(
243                              field, value.get("old")
244                          )
245                          display["new_display"] = resolve_many_to_many(
246                              field, value.get("new")
247                          )
248              except FieldDoesNotExist:
249                  display["label"] = EXTRA_CHANGE_LABELS.get(key) or key.capitalize()
250          result[key] = display
251      return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L194: if not activitylog.data"}
  B2["L195: return None"]
  B3{"L196–197: if not raw_changes"}
  B4["L198: return None"]
  B5{"L199–200: if not obj"}
  B6["L201: return None"]
  B7["L202: result = {}"]
  B8{"L203: for (key, value) in raw_changes.items()"}
  B9{"L204–205: if not value.get('old') and (not value.get('new'))"}
  B10["L206: continue"]
  B11{"L207: if key.startswith('question-')"}
  B12{"L208–209: if activitylog.event"}
  B13["L210–211: question_pk = key.split(#quot… … question = activitylog.event.…"]
  B14{"L212: if question"}
  B15["L213–214: display[#quot;question#quot;]… … display[#quot;label#quot;] = …"]
  B16{"L215: if (form_field := settings_form_fields().get(type(obj), {})…"}
  B17{"L216–218: if key in ('locales', 'content_locales')"}
  B18["L219–220: locale_names = dict(obj.avail… … display[#quot;choices#quot;] …"]
  B19{"L223: if '.' in key"}
  B20["L224: display[#quot;label#quot;] = key.split(#quot;.#quot;)[-1].replace(#quot;_#quot;, #quot; #quot;).cap…"]
  B21{"L226–229: if isinstance(field, (ManyToOneRel, ManyToManyRel))"}
  B22["L230: display[#quot;label#quot;] = field.related_model._meta.verbose_name_p…"]
  B23["L232: display[#quot;label#quot;] = field.verbose_name"]
  B24{"L233–234: case ForeignKey()"}
  B25["L235–238: display[#quot;old_display#quo… … display[#quot;new_display#quo…"]
  B26{"L241: case ManyToManyField()"}
  B27["L242–245: display[#quot;old_display#quo… … display[#quot;new_display#quo…"]
  B28["L248–249: except FieldDoesNotExist: … display[#quot;label#quot;] = …"]
  B29["L250: result[key] = display"]
  B30["L251: return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 --> B8
  B8 -- lặp --> B9
  B8 -- thoát vòng lặp --> B30
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B8
  B11 -- Đúng --> B12
  B11 -- Sai --> B16
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B14
  B14 -- Đúng --> B15
  B14 -- Sai --> B29
  B15 --> B29
  B16 -- Đúng --> B17
  B16 -- Sai --> B19
  B17 -- Đúng --> B18
  B17 -- Sai --> B29
  B18 --> B29
  B19 -- Đúng --> B20
  B19 -- Sai --> B21
  B20 --> B29
  B21 -- Đúng --> B22
  B21 -- Sai --> B23
  B22 --> B24
  B23 --> B24
  B24 -- khớp --> B25
  B24 -- không khớp --> B26
  B25 --> B29
  B26 -- khớp --> B27
  B26 -- không khớp --> B29
  B27 --> B29
  B28 --> B29
  B29 --> B8
  B30 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L194→L195 (Đúng) | U022-WB-02 |
| 2 | L194→L196 (Sai) | U022-WB-01, U022-WB-02 |
| 3 | L197→L198 (Đúng) | U022-WB-02 |
| 4 | L197→L199 (Sai) | U022-WB-01, U022-WB-02 |
| 5 | L200→L201 (Đúng) | U022-WB-02 |
| 6 | L200→L202 (Sai) | U022-WB-01 |
| 7 | L203→L204 (lặp) | U022-WB-01 |
| 8 | L203→L251 (thoát vòng lặp) | U022-WB-01 |
| 9 | L205→L206 (Đúng) | U022-WB-01 |
| 10 | L205→L207 (Sai) | U022-WB-01 |
| 11 | L207→L208 (Đúng) | U022-WB-01 |
| 12 | L207→L215 (Sai) | U022-WB-01 |
| 13 | L209→L210 (Đúng) | U022-WB-01 |
| 14 | L209→L212 (Sai) | U022-WB-01 |
| 15 | L212→L213 (Đúng) | U022-WB-01 |
| 16 | L212→L250 (Sai) | U022-WB-01 |
| 17 | L215→L216 (Đúng) | U022-WB-01 |
| 18 | L215→L223 (Sai) | U022-WB-01 |
| 19 | L218→L219 (Đúng) | U022-WB-01 |
| 20 | L218→L250 (Sai) | U022-WB-01 |
| 21 | L223→L224 (Đúng) | U022-WB-01 |
| 22 | L223→L226 (Sai) | U022-WB-01 |
| 23 | L229→L230 (Đúng) | U022-WB-01 |
| 24 | L229→L232 (Sai) | U022-WB-01 |
| 25 | L234→L235 (khớp) | U022-WB-01 |
| 26 | L234→L241 (không khớp) | U022-WB-01 |
| 27 | L241→L242 (khớp) | U022-WB-01 |
| 28 | L241→L250 (không khớp) | U022-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U022-WB-01 | Kịch bản dựng trong test: covers all key and field branches | assert "ignored" not in result; assert result["question-1"]["question"] is question_obj; assert result["question-1"]["label"] == "What is your role?"; … (+13 assert) | L194→L196 (Sai); L197→L199 (Sai); L200→L202 (Sai); L203→L204 (lặp); L203→L251 (thoát vòng lặp); L205→L206 (Đúng); L205→L207 (Sai); L207→L208 (Đúng); L207→L215 (Sai); L209→L210 (Đúng); L209→L212 (Sai); L212→L213 (Đúng); L212→L250 (Sai); L215→L216 (Đúng); L215→L223 (Sai); L218→L219 (Đúng); L218→L250 (Sai); L223→L224 (Đúng); L223→L226 (Sai); L229→L230 (Đúng); L229→L232 (Sai); L234→L235 (khớp); L234→L241 (không khớp); L241→L242 (khớp); L241→L250 (không khớp) | Pass |
| U022-WB-02 | Kịch bản dựng trong test: returns none for missing data changes or object | assert log_mod.resolve_log_changes(SimpleNamespace(data=None)) is None; assert log_mod.resolve_log_changes(SimpleNamespace(data={"changes": {}})) is None; assert ( log_mod.resolve_log_changes( SimpleNamespace(data={"changes": {"a": {"old": 1}}}, content_object=None) ) is None ) | L194→L195 (Đúng); L194→L196 (Sai); L197→L198 (Đúng); L197→L199 (Sai); L200→L201 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U022-WB-01: `Unit/bo_test_c2/test_U022_resolve_log_changes.py::test_resolve_log_changes_covers_all_key_and_field_branches`
- U022-WB-02: `Unit/bo_test_c2/test_U022_resolve_log_changes.py::test_resolve_log_changes_returns_none_for_missing_data_changes_or_object`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
