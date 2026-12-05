# U081 · `_serialize_changes`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/domain/changes.py`](../../../../src/pretalx/schedule/domain/changes.py) dòng 16–60 |
| Độ phức tạp Radon (CC) | 12 |
| CFG | N = 10 nút, E = 12 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 12 − 10 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_schedule_domain_changes_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_schedule_domain_changes_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
16  def _serialize_changes(changes: dict) -> dict:
17      serialized = {
18          "count": changes["count"],
19          "action": changes["action"],
20          "new_talks": [],
21          "canceled_talks": [],
22          "moved_talks": [],
23      }
24  
25      for talk in changes["new_talks"]:
26          serialized["new_talks"].append(
27              {
28                  "id": talk.id,
29                  "submission_code": (talk.submission.code if talk.submission else None),
30              }
31          )
32  
33      for talk in changes["canceled_talks"]:
34          serialized["canceled_talks"].append(
35              {
36                  "id": talk.id,
37                  "submission_code": (talk.submission.code if talk.submission else None),
38              }
39          )
40  
41      for moved in changes["moved_talks"]:
42          serialized["moved_talks"].append(
43              {
44                  "submission_code": (
45                      moved["submission"].code if moved["submission"] else None
46                  ),
47                  "old_start": (
48                      moved["old_start"].isoformat() if moved["old_start"] else None
49                  ),
50                  "new_start": (
51                      moved["new_start"].isoformat() if moved["new_start"] else None
52                  ),
53                  "old_room": moved["old_room"].pk if moved["old_room"] else None,
54                  "new_room": moved["new_room"].pk if moved["new_room"] else None,
55                  "new_info": moved["new_info"],
56                  "new_slot_id": moved["new_slot"].id if moved["new_slot"] else None,
57              }
58          )
59  
60      return serialized
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L17: serialized = {"]
  B2{"L25: for talk in changes['new_talks']"}
  B3["L26: serialized[#quot;new_talks#quot;].append("]
  B4{"L33: for talk in changes['canceled_talks']"}
  B5["L34: serialized[#quot;canceled_talks#quot;].append("]
  B6{"L41: for moved in changes['moved_talks']"}
  B7["L42: serialized[#quot;moved_talks#quot;].append("]
  B8["L60: return serialized"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B4
  B3 --> B2
  B4 -- lặp --> B5
  B4 -- thoát vòng lặp --> B6
  B5 --> B4
  B6 -- lặp --> B7
  B6 -- thoát vòng lặp --> B8
  B7 --> B6
  B8 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L25→L26 (lặp) | U081-WB-01 |
| 2 | L25→L33 (thoát vòng lặp) | U081-WB-01 |
| 3 | L33→L34 (lặp) | U081-WB-01 |
| 4 | L33→L41 (thoát vòng lặp) | U081-WB-01 |
| 5 | L41→L42 (lặp) | U081-WB-01 |
| 6 | L41→L60 (thoát vòng lặp) | U081-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U081-WB-01 | Kịch bản dựng trong test: handles all populated and none fields | assert result == { "count": 6, "action": "update", "new_talks": [ {"id": 1, "submission_code": "S1"}, {"id": 2, "submission_code": None}, ], "canceled_talks": [ {"id": 3, "submission_code": "S2"}, {"id": 4, "submission_code": None}, ], "moved_talks": [ { "submission_code": "S3", "old_start": "2025-… | L25→L26 (lặp); L25→L33 (thoát vòng lặp); L33→L34 (lặp); L33→L41 (thoát vòng lặp); L41→L42 (lặp); L41→L60 (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U081-WB-01: `Unit/whitebox/test_schedule_domain_changes_units.py::test_serialize_changes_handles_all_populated_and_none_fields`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
