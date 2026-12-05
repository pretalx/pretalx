# U048 · `build_changelog`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/domain/changelog.py`](../../../../src/pretalx/schedule/domain/changelog.py) dòng 11–62 |
| Độ phức tạp Radon (CC) | 15 |
| CFG | N = 17 nút, E = 22 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (= E − N + 2 = 22 − 17 + 2) |
| Nhánh C2 | 12/12 |
| Số test case | 3 |
| File test | [`test_schedule_domain_changelog_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_schedule_domain_changelog_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
11  def build_changelog(event, limit=None):
12      """Return released schedules of ``event`` hydrated for changelog-style
13      presentation (used by the Atom feed).
14      """
15      schedules = list(published_schedules(event))
16      if not schedules:
17          return schedules
18      if limit:
19          schedules = schedules[: limit + 1]
20  
21      for i, schedule in enumerate(schedules):
22          schedule.__dict__["previous_schedule"] = (
23              schedules[i + 1] if i + 1 < len(schedules) else None
24          )
25  
26      slots = list(
27          TalkSlot.objects.filter(
28              schedule_id__in=[s.pk for s in schedules],
29              room__isnull=False,
30              start__isnull=False,
31              is_visible=True,
32              submission__isnull=False,
33          )
34      )
35  
36      # We populate rooms and submissions manually, as otherwise the query will
37      # return each room and each submission roughly once per version, resulting
38      # in tens of thousands of wide rows for events with many releases.
39      rooms = {
40          room.pk: room
41          for room in Room.objects.filter(pk__in={slot.room_id for slot in slots})
42      }
43      submissions = {
44          submission.pk: submission
45          for submission in Submission.all_objects.filter(
46              pk__in={slot.submission_id for slot in slots}
47          ).with_sorted_speakers()
48      }
49      for submission in submissions.values():
50          submission.event = event
51      schedules_by_id = {schedule.pk: schedule for schedule in schedules}
52  
53      slots_by_schedule = defaultdict(list)
54      for slot in slots:
55          slot.room = rooms[slot.room_id]
56          slot.submission = submissions[slot.submission_id]
57          slot.schedule = schedules_by_id[slot.schedule_id]
58          slots_by_schedule[slot.schedule_id].append(slot)
59      for schedule in schedules:
60          schedule.__dict__["scheduled_talks"] = slots_by_schedule.get(schedule.pk, [])
61  
62      return schedules[:limit] if limit else schedules
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L15–16: if not schedules"}
  B2["L17: return schedules"]
  B3{"L18: if limit"}
  B4["L19: schedules = schedules[: limit + 1]"]
  B5{"L21: for (i, schedule) in enumerate(schedules)"}
  B6["L22: schedule.__dict__[#quot;previous_schedule#quot;] = ("]
  B7["L26–43: slots = list( … submissions = {"]
  B8{"L49: for submission in submissions.values()"}
  B9["L50: submission.event = event"]
  B10["L51–53: schedules_by_id = {schedule.p… … slots_by_schedule = defaultdi…"]
  B11{"L54: for slot in slots"}
  B12["L55–58: slot.room = rooms[slot.room_i… … slots_by_schedule[slot.schedu…"]
  B13{"L59: for schedule in schedules"}
  B14["L60: schedule.__dict__[#quot;scheduled_talks#quot;] = slots_by_schedule.ge…"]
  B15["L62: return schedules[:limit] if limit else schedules"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- lặp --> B6
  B5 -- thoát vòng lặp --> B7
  B6 --> B5
  B7 --> B8
  B8 -- lặp --> B9
  B8 -- thoát vòng lặp --> B10
  B9 --> B8
  B10 --> B11
  B11 -- lặp --> B12
  B11 -- thoát vòng lặp --> B13
  B12 --> B11
  B13 -- lặp --> B14
  B13 -- thoát vòng lặp --> B15
  B14 --> B13
  B15 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L16→L17 (Đúng) | U048-WB-03 |
| 2 | L16→L18 (Sai) | U048-WB-01, U048-WB-02 |
| 3 | L18→L19 (Đúng) | U048-WB-02 |
| 4 | L18→L21 (Sai) | U048-WB-01 |
| 5 | L21→L22 (lặp) | U048-WB-01, U048-WB-02 |
| 6 | L21→L26 (thoát vòng lặp) | U048-WB-01, U048-WB-02 |
| 7 | L49→L50 (lặp) | U048-WB-01 |
| 8 | L49→L51 (thoát vòng lặp) | U048-WB-01, U048-WB-02 |
| 9 | L54→L55 (lặp) | U048-WB-01 |
| 10 | L54→L59 (thoát vòng lặp) | U048-WB-01, U048-WB-02 |
| 11 | L59→L60 (lặp) | U048-WB-01, U048-WB-02 |
| 12 | L59→L62 (thoát vòng lặp) | U048-WB-01, U048-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U048-WB-01 | Kịch bản dựng trong test: hydrates schedules without limit | assert result == [s1, s2]; assert s1.previous_schedule is s2; assert s2.previous_schedule is None; … (+6 assert) | L16→L18 (Sai); L18→L21 (Sai); L21→L22 (lặp); L21→L26 (thoát vòng lặp); L49→L50 (lặp); L49→L51 (thoát vòng lặp); L54→L55 (lặp); L54→L59 (thoát vòng lặp); L59→L60 (lặp); L59→L62 (thoát vòng lặp) | Pass |
| U048-WB-02 | Kịch bản dựng trong test: applies limit while keeping previous schedule | assert result == [s1]; assert s1.previous_schedule is s2; assert s1.scheduled_talks == [] | L16→L18 (Sai); L18→L19 (Đúng); L21→L22 (lặp); L21→L26 (thoát vòng lặp); L49→L51 (thoát vòng lặp); L54→L59 (thoát vòng lặp); L59→L60 (lặp); L59→L62 (thoát vòng lặp) | Pass |
| U048-WB-03 | Kịch bản dựng trong test: returns empty when no schedules | assert changelog.build_changelog(event) == [] | L16→L17 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U048-WB-01: `Unit/whitebox/test_schedule_domain_changelog_units.py::test_build_changelog_hydrates_schedules_without_limit`
- U048-WB-02: `Unit/whitebox/test_schedule_domain_changelog_units.py::test_build_changelog_applies_limit_while_keeping_previous_schedule`
- U048-WB-03: `Unit/whitebox/test_schedule_domain_changelog_units.py::test_build_changelog_returns_empty_when_no_schedules`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
