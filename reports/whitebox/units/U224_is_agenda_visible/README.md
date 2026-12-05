# U224 · `is_agenda_visible`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 6/6 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/agenda/rules.py`](../../../../src/pretalx/agenda/rules.py) dòng 39–46 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 4 |
| File test | [`test_U224_is_agenda_visible.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U224_is_agenda_visible.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
38  @rules.predicate
39  def is_agenda_visible(user, event):
40      event = event.event
41      return bool(
42          event
43          and event.is_public
44          and event.get_feature_flag("show_schedule")
45          and event.current_schedule
46      )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L40–41: event = event.event … return bool("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `event` (L42) | toán hạng and | Đúng: U224-WB-02, U224-WB-01, U224-WB-03 | Sai: U224-WB-04 |
| 2 | `event.is_public` (L43) | toán hạng and | Đúng: U224-WB-01, U224-WB-03 | Sai: U224-WB-02 |
| 3 | `event.get_feature_flag("show_schedule")` (L44) | toán hạng and | Đúng: U224-WB-03 | Sai: U224-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U224-WB-01 | is_public=True; show_schedule=False; has_schedule=True | expected=False ¦ assert is_agenda_visible(None, event) is expected | event = Đúng; event.is_public = Đúng; event.get_feature_flag("show_schedule") = Sai | Pass |
| U224-WB-02 | is_public=False; show_schedule=True; has_schedule=True | expected=False ¦ assert is_agenda_visible(None, event) is expected | event = Đúng; event.is_public = Sai | Pass |
| U224-WB-03 | is_public=True; show_schedule=True; has_schedule=False | expected=False ¦ assert is_agenda_visible(None, event) is expected | event = Đúng; event.is_public = Đúng; event.get_feature_flag("show_schedule") = Đúng | Pass |
| U224-WB-04 | Kịch bản dựng trong test: when wrapped object has no event | assert is_agenda_visible(None, ObjectWithoutEvent()) is False | event = Sai | Pass |

Test tương ứng (pytest node id):

- U224-WB-01: `Unit/bo_test_c2/test_U224_is_agenda_visible.py::test_is_agenda_visible_branches[True-False-True-False]`
- U224-WB-02: `Unit/bo_test_c2/test_U224_is_agenda_visible.py::test_is_agenda_visible_branches[False-True-True-False]`
- U224-WB-03: `Unit/bo_test_c2/test_U224_is_agenda_visible.py::test_is_agenda_visible_branches[True-True-False-False]`
- U224-WB-04: `Unit/bo_test_c2/test_U224_is_agenda_visible.py::test_is_agenda_visible_when_wrapped_object_has_no_event`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
