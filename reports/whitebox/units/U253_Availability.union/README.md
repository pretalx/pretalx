# U253 · `Availability.union`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/models/availability.py`](../../../../src/pretalx/schedule/models/availability.py) dòng 144–161 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 10 nút, E = 12 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 12 − 10 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 2 |
| File test | [`test_schedule_models_availability_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_schedule_models_availability_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
143      @classmethod
144      def union(cls, availabilities: list["Availability"]) -> list["Availability"]:
145          """Return the minimal list of Availability objects which are covered by
146          at least one given Availability."""
147          availabilities = list(availabilities)
148          if not availabilities:
149              return []
150  
151          availabilities = sorted(availabilities, key=lambda avail: avail.start)
152          result = [availabilities[0]]
153          availabilities = availabilities[1:]
154  
155          for avail in availabilities:
156              if avail.overlaps(result[-1], False):
157                  result[-1] = result[-1].merge_with(avail)
158              else:
159                  result.append(avail)
160  
161          return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L147–148: if not availabilities"}
  B2["L149: return []"]
  B3["L151–153: availabilities = sorted(avail… … availabilities = availabiliti…"]
  B4{"L155: for avail in availabilities"}
  B5{"L156: if avail.overlaps(result[-1], False)"}
  B6["L157: result[-1] = result[-1].merge_with(avail)"]
  B7["L159: result.append(avail)"]
  B8["L161: return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> B4
  B4 -- lặp --> B5
  B4 -- thoát vòng lặp --> B8
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B4
  B7 --> B4
  B8 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L148→L149 (Đúng) | U253-WB-02 |
| 2 | L148→L151 (Sai) | U253-WB-01 |
| 3 | L155→L156 (lặp) | U253-WB-01 |
| 4 | L155→L161 (thoát vòng lặp) | U253-WB-01 |
| 5 | L156→L157 (Đúng) | U253-WB-01 |
| 6 | L156→L159 (Sai) | U253-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U253-WB-01 | Kịch bản dựng trong test: merges overlapping and keeps disjoint | assert len(result) == 2; assert (result[0].start.hour, result[0].end.hour) == (9, 12); assert (result[1].start.hour, result[1].end.hour) == (14, 16) | L148→L151 (Sai); L155→L156 (lặp); L155→L161 (thoát vòng lặp); L156→L157 (Đúng); L156→L159 (Sai) | Pass |
| U253-WB-02 | Kịch bản dựng trong test: empty list | assert Availability.union([]) == [] | L148→L149 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U253-WB-01: `Unit/whitebox/test_schedule_models_availability_units.py::test_availability_union_merges_overlapping_and_keeps_disjoint`
- U253-WB-02: `Unit/whitebox/test_schedule_models_availability_units.py::test_availability_union_empty_list`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
