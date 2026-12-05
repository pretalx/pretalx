# U256 · `_build_datetime`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/forms/question.py`](../../../../src/pretalx/submission/interfaces/forms/question.py) dòng 193–210 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 2 |
| File test | [`test_submission_forms_question_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_forms_question_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
193  def _build_datetime(*, question, initial, help_text, **kwargs):
194      attrs = {}
195      if question.min_datetime:
196          attrs["min"] = question.min_datetime.isoformat()
197      if question.max_datetime:
198          attrs["max"] = question.max_datetime.isoformat()
199      field = DateTimeField(
200          widget=HtmlDateTimeInput(attrs=attrs),
201          help_text=help_text,
202          initial=(
203              dt.datetime.fromisoformat(initial).astimezone(question.event.tz)
204              if initial
205              else None
206          ),
207      )
208      _attach_validator(field, question.min_datetime, MinDateTimeValidator)
209      _attach_validator(field, question.max_datetime, MaxDateTimeValidator)
210      return field
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L194–195: if question.min_datetime"}
  B2["L196: attrs[#quot;min#quot;] = question.min_datetime.isoformat()"]
  B3{"L197: if question.max_datetime"}
  B4["L198: attrs[#quot;max#quot;] = question.max_datetime.isoformat()"]
  B5["L199–210: field = DateTimeField( … return field"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L195→L196 (Đúng) | U256-WB-02 |
| 2 | L195→L197 (Sai) | U256-WB-01 |
| 3 | L197→L198 (Đúng) | U256-WB-02 |
| 4 | L197→L199 (Sai) | U256-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U256-WB-01 | min_dt=None; max_dt=None; initial=None | expected_validators=() ¦ assert tuple(type(v) for v in field.validators) == expected_validators; assert field.widget.attrs["min"] == min_dt.isoformat(); assert "min" not in field.widget.attrs; … (+4 assert) | L195→L197 (Sai); L197→L199 (Sai) | Pass |
| U256-WB-02 | min_dt=datetime.datetime(2026, 1, 1, 9, 0, tzinfo=datetime.timezone.utc); max_dt=datetime.datetime(2026, 1, 2, 18, 0, tzinfo=datetime.timezone.utc); initial='2026-01-01T12:00:00+00:00' | expected_validators=(<class 'pretalx.common.forms.validators.MinDateTimeValidator'>, <class 'pretal… ¦ assert tuple(type(v) for v in field.validators) == expected_validators; assert field.widget.attrs["min"] == min_dt.isoformat(); assert "min" not in field.widget.attrs; … (+4 assert) | L195→L196 (Đúng); L197→L198 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U256-WB-01: `Unit/whitebox/test_submission_forms_question_units.py::test_build_datetime_sets_bounds_validators_and_initial[None-None-None-expected_validators1]`
- U256-WB-02: `Unit/whitebox/test_submission_forms_question_units.py::test_build_datetime_sets_bounds_validators_and_initial[min_dt0-max_dt0-2026-01-01T12:00:00+00:00-expected_validators0]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
