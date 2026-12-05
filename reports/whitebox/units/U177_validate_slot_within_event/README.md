# U177 · `validate_slot_within_event`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/validators/slot.py`](../../../../src/pretalx/schedule/validators/slot.py) dòng 8–14 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 8 nút, E = 10 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 10 − 8 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 4 |
| File test | [`test_U177_validate_slot_within_event.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U177_validate_slot_within_event.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 8  def validate_slot_within_event(value, *, event):
 9      if not value or not event:
10          return
11      if event.datetime_from and value < event.datetime_from:
12          raise ValidationError(_("Scheduled times cannot be before the event starts."))
13      if event.datetime_to and value > event.datetime_to:
14          raise ValidationError(_("Scheduled times cannot be after the event ends."))
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L9: if not value or not event"}
  B2["L10: return"]
  B3{"L11: if event.datetime_from and value #lt; event.datetime_from"}
  B4["L12: raise ValidationError(_(#quot;Scheduled times cannot be before t…"]
  B5{"L13: if event.datetime_to and value #gt; event.datetime_to"}
  B6["L14: raise ValidationError(_(#quot;Scheduled times cannot be after th…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> EXIT
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L9→L10 (Đúng) | U177-WB-02 |
| 2 | L9→L11 (Sai) | U177-WB-04, U177-WB-01, U177-WB-03 |
| 3 | L11→L12 (Đúng) | U177-WB-04 |
| 4 | L11→L13 (Sai) | U177-WB-01, U177-WB-03 |
| 5 | L13→L14 (Đúng) | U177-WB-03 |
| 6 | L13→thoát hàm (Sai) | U177-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U177-WB-01 | value=datetime.datetime(2025, 5, 1, 10, 0, tzinfo=datetime.timezone.utc); event=namespace(datetime_from=None, datetime_to=None) | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L9→L11 (Sai); L11→L13 (Sai); L13→thoát hàm (Sai) | Pass |
| U177-WB-02 | value=None; event=namespace(datetime_from=datetime.datetime(2025, 5, 1, 9, 0, tzinfo=datetime.tim… | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L9→L10 (Đúng) | Pass |
| U177-WB-03 | Kịch bản dựng trong test: rejects after end | ném ValidationError | L9→L11 (Sai); L11→L13 (Sai); L13→L14 (Đúng) | Pass |
| U177-WB-04 | Kịch bản dựng trong test: rejects before start | ném ValidationError | L9→L11 (Sai); L11→L12 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U177-WB-01: `Unit/bo_test_c2/test_U177_validate_slot_within_event.py::test_validate_slot_within_event_allows_valid_or_missing_bounds[value2-event2]`
- U177-WB-02: `Unit/bo_test_c2/test_U177_validate_slot_within_event.py::test_validate_slot_within_event_allows_valid_or_missing_bounds[None-event0]`
- U177-WB-03: `Unit/bo_test_c2/test_U177_validate_slot_within_event.py::test_validate_slot_within_event_rejects_after_end`
- U177-WB-04: `Unit/bo_test_c2/test_U177_validate_slot_within_event.py::test_validate_slot_within_event_rejects_before_start`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
