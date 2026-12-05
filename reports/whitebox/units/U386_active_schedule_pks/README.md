# U386 · `active_schedule_pks`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/domain/room.py`](../../../../src/pretalx/schedule/domain/room.py) dòng 35–39 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_schedule_domain_room_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_schedule_domain_room_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
35  def active_schedule_pks(event):
36      pks = [event.wip_schedule.pk]
37      if current_schedule := event.current_schedule:
38          pks.append(current_schedule.pk)
39      return pks
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L36–37: if (current_schedule := event.current_schedule)"}
  B2["L38: pks.append(current_schedule.pk)"]
  B3["L39: return pks"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L37→L38 (Đúng) | U386-WB-01 |
| 2 | L37→L39 (Sai) | U386-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U386-WB-01 | Kịch bản dựng trong test: with current schedule | assert active_schedule_pks(event) == [10, 20] | L37→L38 (Đúng) | Pass |
| U386-WB-02 | Kịch bản dựng trong test: without current schedule | assert active_schedule_pks(event) == [10] | L37→L39 (Sai) | Pass |

Test tương ứng (pytest node id):

- U386-WB-01: `Unit/whitebox/test_schedule_domain_room_units.py::test_active_schedule_pks_with_current_schedule`
- U386-WB-02: `Unit/whitebox/test_schedule_domain_room_units.py::test_active_schedule_pks_without_current_schedule`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
