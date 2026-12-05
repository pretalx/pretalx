# U056 · `calculate_schedule_changes`

**Đã phủ đủ C2: 18/18 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/domain/changes.py`](../../../../src/pretalx/schedule/domain/changes.py) dòng 166–243 |
| Độ phức tạp Radon (CC) | 14 |
| CFG | N = 26 nút, E = 34 cạnh |
| V(G) = số quyết định + 1 | 9 + 1 = 10 (= E − N + 2 = 34 − 26 + 2) |
| Nhánh C2 | 18/18 |
| Số test case | 2 |
| File test | [`test_U056_calculate_schedule_changes.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U056_calculate_schedule_changes.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
166  def calculate_schedule_changes(schedule) -> dict:
167      result = {
168          "count": 0,
169          "action": "update",
170          "new_talks": [],
171          "canceled_talks": [],
172          "moved_talks": [],
173      }
174  
175      if not schedule.previous_schedule:
176          result["action"] = "create"
177          return result
178  
179      class Slot(NamedTuple):
180          submission: object
181          room: object
182          local_start: object
183  
184      old_slots = {
185          Slot(slot.submission, slot.room, slot.local_start): slot
186          for slot in schedule.previous_schedule.scheduled_talks
187      }
188      new_slots = {
189          Slot(slot.submission, slot.room, slot.local_start): slot
190          for slot in schedule.scheduled_talks
191      }
192  
193      old_slot_set = set(old_slots.keys())
194      new_slot_set = set(new_slots.keys())
195      old_submissions = {slot.submission for slot in old_slots}
196      new_submissions = {slot.submission for slot in new_slots}
197      handled_submissions = set()
198      new_by_submission = defaultdict(list)
199      old_by_submission = defaultdict(list)
200  
201      for slot in new_slot_set:
202          new_by_submission[slot.submission].append(new_slots[slot])
203      for slot in old_slot_set:
204          old_by_submission[slot.submission].append(old_slots[slot])
205  
206      moved_or_missing = old_slot_set - new_slot_set - {None}
207      moved_or_new = new_slot_set - old_slot_set - {None}
208  
209      for entry in moved_or_missing:
210          if entry.submission in handled_submissions:
211              continue
212          if entry.submission not in new_submissions:
213              result["canceled_talks"] += old_by_submission[entry.submission]
214          else:
215              new, canceled, moved = _handle_submission_move(
216                  entry.submission, old_slots, new_slots
217              )
218              result["new_talks"] += new
219              result["canceled_talks"] += canceled
220              result["moved_talks"] += moved
221          handled_submissions.add(entry.submission)
222  
223      for entry in moved_or_new:
224          if entry.submission in handled_submissions:
225              continue
226          if entry.submission not in old_submissions:
227              result["new_talks"] += new_by_submission[entry.submission]
228          else:
229              new, canceled, moved = _handle_submission_move(
230                  entry.submission, old_slots, new_slots
231              )
232              result["new_talks"] += new
233              result["canceled_talks"] += canceled
234              result["moved_talks"] += moved
235          handled_submissions.add(entry.submission)
236  
237      result["count"] = (
238          len(result["new_talks"])
239          + len(result["canceled_talks"])
240          + len(result["moved_talks"])
241      )
242  
243      return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L167–175: if not schedule.previous_schedule"}
  B2["L176–177: result[#quot;action#quot;] = … … return result"]
  B3["L179–199: class Slot(NamedTuple): … old_by_submission = defaultdi…"]
  B4["L180–182: submission: object … local_start: object"]
  B5{"L201: for slot in new_slot_set"}
  B6["L202: new_by_submission[slot.submission].append(new_slots[slot])"]
  B7{"L203: for slot in old_slot_set"}
  B8["L204: old_by_submission[slot.submission].append(old_slots[slot])"]
  B9["L206–207: moved_or_missing = old_slot_s… … moved_or_new = new_slot_set -…"]
  B10{"L209: for entry in moved_or_missing"}
  B11{"L210: if entry.submission in handled_submissions"}
  B12["L211: continue"]
  B13{"L212: if entry.submission not in new_submissions"}
  B14["L213: result[#quot;canceled_talks#quot;] += old_by_submission[entry.submiss…"]
  B15["L215–220: new, canceled, moved = _handl… … result[#quot;moved_talks#quot…"]
  B16["L221: handled_submissions.add(entry.submission)"]
  B17{"L223: for entry in moved_or_new"}
  B18{"L224: if entry.submission in handled_submissions"}
  B19["L225: continue"]
  B20{"L226: if entry.submission not in old_submissions"}
  B21["L227: result[#quot;new_talks#quot;] += new_by_submission[entry.submission]"]
  B22["L229–234: new, canceled, moved = _handl… … result[#quot;moved_talks#quot…"]
  B23["L235: handled_submissions.add(entry.submission)"]
  B24["L237–243: result[#quot;count#quot;] = ( … return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> B5
  B4 --> EXIT
  B5 -- lặp --> B6
  B5 -- thoát vòng lặp --> B7
  B6 --> B5
  B7 -- lặp --> B8
  B7 -- thoát vòng lặp --> B9
  B8 --> B7
  B9 --> B10
  B10 -- lặp --> B11
  B10 -- thoát vòng lặp --> B17
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B10
  B13 -- Đúng --> B14
  B13 -- Sai --> B15
  B14 --> B16
  B15 --> B16
  B16 --> B10
  B17 -- lặp --> B18
  B17 -- thoát vòng lặp --> B24
  B18 -- Đúng --> B19
  B18 -- Sai --> B20
  B19 --> B17
  B20 -- Đúng --> B21
  B20 -- Sai --> B22
  B21 --> B23
  B22 --> B23
  B23 --> B17
  B24 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L175→L176 (Đúng) | U056-WB-02 |
| 2 | L175→L179 (Sai) | U056-WB-01 |
| 3 | L201→L202 (lặp) | U056-WB-01 |
| 4 | L201→L203 (thoát vòng lặp) | U056-WB-01 |
| 5 | L203→L204 (lặp) | U056-WB-01 |
| 6 | L203→L206 (thoát vòng lặp) | U056-WB-01 |
| 7 | L209→L210 (lặp) | U056-WB-01 |
| 8 | L209→L223 (thoát vòng lặp) | U056-WB-01 |
| 9 | L210→L211 (Đúng) | U056-WB-01 |
| 10 | L210→L212 (Sai) | U056-WB-01 |
| 11 | L212→L213 (Đúng) | U056-WB-01 |
| 12 | L212→L215 (Sai) | U056-WB-01 |
| 13 | L223→L224 (lặp) | U056-WB-01 |
| 14 | L223→L237 (thoát vòng lặp) | U056-WB-01 |
| 15 | L224→L225 (Đúng) | U056-WB-01 |
| 16 | L224→L226 (Sai) | U056-WB-01 |
| 17 | L226→L227 (Đúng) | U056-WB-01 |
| 18 | L226→L229 (Sai) | U056-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U056-WB-01 | Kịch bản dựng trong test: covers new canceled moved and duplicates | assert result["action"] == "update"; assert set(result["canceled_talks"]) == {old_can_1, old_can_2}; assert set(result["new_talks"]) == {new_new_1, new_new_2, new_gain_extra}; … (+5 assert) | L175→L179 (Sai); L201→L202 (lặp); L201→L203 (thoát vòng lặp); L203→L204 (lặp); L203→L206 (thoát vòng lặp); L209→L210 (lặp); L209→L223 (thoát vòng lặp); L210→L211 (Đúng); L210→L212 (Sai); L212→L213 (Đúng); L212→L215 (Sai); L223→L224 (lặp); L223→L237 (thoát vòng lặp); L224→L225 (Đúng); L224→L226 (Sai); L226→L227 (Đúng); L226→L229 (Sai) | Pass |
| U056-WB-02 | Kịch bản dựng trong test: first schedule | assert changes.calculate_schedule_changes(schedule) == { "count": 0, "action": "create", "new_talks": [], "canceled_talks": [], "moved_talks": [], } | L175→L176 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U056-WB-01: `Unit/bo_test_c2/test_U056_calculate_schedule_changes.py::test_calculate_schedule_changes_covers_new_canceled_moved_and_duplicates`
- U056-WB-02: `Unit/bo_test_c2/test_U056_calculate_schedule_changes.py::test_calculate_schedule_changes_first_schedule`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
