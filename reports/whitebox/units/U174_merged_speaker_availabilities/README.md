# U174 · `merged_speaker_availabilities`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/domain/availability.py`](../../../../src/pretalx/schedule/domain/availability.py) dòng 24–53 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 13 nút, E = 16 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 16 − 13 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 1 |
| File test | [`test_U174_merged_speaker_availabilities.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U174_merged_speaker_availabilities.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
24  def merged_speaker_availabilities(schedule):
25      """Returns a ``{slot_pk: [Availability, ...]}`` dict.
26  
27      One pass for the full schedule rather than per-session access
28      to cut down on queries.
29      """
30      event = schedule.event
31      speaker_avails = collections.defaultdict(list)
32      for avail in event.valid_availabilities.filter(person__isnull=False):
33          speaker_avails[avail.person_id].append(avail)
34  
35      result = {}
36      talks = (
37          schedule.talks.filter(submission__isnull=False)
38          .select_related("submission")
39          .with_sorted_speakers()
40      )
41      for talk in talks:
42          speaker_sets = [
43              speaker_avails[speaker.pk]
44              for speaker in talk.submission.sorted_speakers
45              if speaker_avails[speaker.pk]
46          ]
47          if len(speaker_sets) == 1:
48              result[talk.id] = Availability.union(speaker_sets[0])
49          elif speaker_sets:
50              result[talk.id] = Availability.intersection(*speaker_sets)
51          else:
52              result[talk.id] = []
53      return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L30–31: event = schedule.event … speaker_avails = collections.…"]
  B2{"L32: for avail in event.valid_availabilities.filter(person__isnu…"}
  B3["L33: speaker_avails[avail.person_id].append(avail)"]
  B4["L35–36: result = {} … talks = ("]
  B5{"L41: for talk in talks"}
  B6{"L42–47: if len(speaker_sets) == 1"}
  B7["L48: result[talk.id] = Availability.union(speaker_sets[0])"]
  B8{"L49: if speaker_sets"}
  B9["L50: result[talk.id] = Availability.intersection(*speaker_sets)"]
  B10["L52: result[talk.id] = []"]
  B11["L53: return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B4
  B3 --> B2
  B4 --> B5
  B5 -- lặp --> B6
  B5 -- thoát vòng lặp --> B11
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B5
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B5
  B10 --> B5
  B11 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L32→L33 (lặp) | U174-WB-01 |
| 2 | L32→L35 (thoát vòng lặp) | U174-WB-01 |
| 3 | L41→L42 (lặp) | U174-WB-01 |
| 4 | L41→L53 (thoát vòng lặp) | U174-WB-01 |
| 5 | L47→L48 (Đúng) | U174-WB-01 |
| 6 | L47→L49 (Sai) | U174-WB-01 |
| 7 | L49→L50 (Đúng) | U174-WB-01 |
| 8 | L49→L52 (Sai) | U174-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U174-WB-01 | Kịch bản dựng trong test: handles zero one and multiple speakers | assert result == { 10: [], 11: ["union", a1], 12: ["intersection", [a1], [a2, a3]], } | L32→L33 (lặp); L32→L35 (thoát vòng lặp); L41→L42 (lặp); L41→L53 (thoát vòng lặp); L47→L48 (Đúng); L47→L49 (Sai); L49→L50 (Đúng); L49→L52 (Sai) | Pass |

Test tương ứng (pytest node id):

- U174-WB-01: `Unit/bo_test_c2/test_U174_merged_speaker_availabilities.py::test_merged_speaker_availabilities_handles_zero_one_and_multiple_speakers`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
