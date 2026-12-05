# U393 · `question_scope_filters`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/filters.py`](../../../../src/pretalx/submission/interfaces/filters.py) dòng 261–287 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U393_question_scope_filters.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U393_question_scope_filters.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
261  def question_scope_filters(context):
262      return [
263          QuestionRoleFilter(
264              name="role",
265              label=_("Recipients"),
266              choices=[
267                  FilterChoice("accepted", _("Accepted or confirmed speakers")),
268                  FilterChoice("confirmed", _("Confirmed speakers")),
269              ],
270              empty_label=phrases.base.all_choices,
271          ),
272          ModelChoiceFilter(
273              name="track",
274              label=_("Track"),
275              empty_label=_("All tracks"),
276              queryset=lambda bound: (
277                  bound.event.tracks.all() if bound.event.has_active_tracks else []
278              ),
279          ),
280          ModelChoiceFilter(
281              name="submission_type",
282              label=_("Session type"),
283              empty_label=_("All session types"),
284              color_field="",
285              queryset=lambda bound: bound.event.submission_types.all(),
286          ),
287      ]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L262: return ["]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `bound.event.has_active_tracks` (L277) | biểu thức ba ngôi | Đúng: U393-WB-02 | Sai: U393-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U393-WB-01 | has_active_tracks=False | assert [flt.name for flt in result] == ["role", "track", "submission_type"]; assert track_qs == (["track-1"] if has_active_tracks else []); assert type_qs == ["type-1"] | bound.event.has_active_tracks = Sai | Pass |
| U393-WB-02 | has_active_tracks=True | assert [flt.name for flt in result] == ["role", "track", "submission_type"]; assert track_qs == (["track-1"] if has_active_tracks else []); assert type_qs == ["type-1"] | bound.event.has_active_tracks = Đúng | Pass |

Test tương ứng (pytest node id):

- U393-WB-01: `Unit/bo_test_c2/test_U393_question_scope_filters.py::test_question_scope_filters_structure_and_querysets[False]`
- U393-WB-02: `Unit/bo_test_c2/test_U393_question_scope_filters.py::test_question_scope_filters_structure_and_querysets[True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
