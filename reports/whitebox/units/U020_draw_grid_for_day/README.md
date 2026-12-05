# U020 · `draw_grid_for_day`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/agenda/views/ascii.py`](../../../../src/pretalx/agenda/views/ascii.py) dòng 185–234 |
| Độ phức tạp Radon (CC) | 19 |
| CFG | N = 8 nút, E = 9 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 9 − 8 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 2 |
| File test | [`test_U020_draw_grid_for_day.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U020_draw_grid_for_day.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
185  def draw_grid_for_day(day, col_width=20):
186      talk_list = sorted(
187          (talk for room in day["rooms"] for talk in room.get("talks", [])),
188          key=lambda x: x.start,
189      )
190      if not talk_list:
191          return None
192  
193      global_start = day.get("first_start", min(talk.start for talk in talk_list))
194      global_end = day.get("last_end", max(talk.local_end for talk in talk_list))
195      talks_by_room = {
196          strip_control_characters(r["name"]): r["talks"] for r in day["rooms"]
197      }
198      cards_by_id = {talk.pk: talk_card(talk, col_width) for talk in talk_list}
199      rooms = list(talks_by_room.keys())
200      lines = ["        | " + " | ".join(f"{room:<{col_width - 2}}" for room in rooms)]
201      tick_times = rrule.rrule(
202          rrule.HOURLY, byminute=(0, 30), dtstart=global_start, until=global_end
203      )
204  
205      for hour in rrule.rrule(
206          rrule.HOURLY, byminute=range(0, 60, 5), dtstart=global_start, until=global_end
207      ):
208          starting_events = {
209              room: next((e for e in talks_by_room[room] if e.start == hour), None)
210              for room in rooms
211          }
212          running_events = {
213              room: next(
214                  (e for e in talks_by_room[room] if e.start < hour < e.local_end), None
215              )
216              for room in rooms
217          }
218          ending_events = {
219              room: next((e for e in talks_by_room[room] if e.local_end == hour), None)
220              for room in rooms
221          }
222          lines.append(
223              draw_dt_line(
224                  hour,
225                  hour in tick_times,
226                  starting_events,
227                  running_events,
228                  ending_events,
229                  rooms,
230                  col_width,
231                  cards_by_id,
232              )
233          )
234      return "\n".join(lines)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L186–190: if not talk_list"}
  B2["L191: return None"]
  B3["L193–201: global_start = day.get(#quot;… … tick_times = rrule.rrule("]
  B4{"L205: for hour in rrule.rrule(rrule.HOURLY, byminute=range(0, 60,…"}
  B5["L208–222: starting_events = { … lines.append("]
  B6["L234: return #quot;\n#quot;.join(lines)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> B4
  B4 -- lặp --> B5
  B4 -- thoát vòng lặp --> B6
  B5 --> B4
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L190→L191 (Đúng) | U020-WB-02 |
| 2 | L190→L193 (Sai) | U020-WB-01 |
| 3 | L205→L208 (lặp) | U020-WB-01 |
| 4 | L205→L234 (thoát vòng lặp) | U020-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U020-WB-01 | Kịch bản dựng trong test: renders talk schedule | assert "Room" in result; assert "10:00" in result; assert "Talk" in result | L190→L193 (Sai); L205→L208 (lặp); L205→L234 (thoát vòng lặp) | Pass |
| U020-WB-02 | Kịch bản dựng trong test: returns none without talks | assert ascii_schedule.draw_grid_for_day({"rooms": [{"name": "Room", "talks": []}]}) is None | L190→L191 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U020-WB-01: `Unit/bo_test_c2/test_U020_draw_grid_for_day.py::test_draw_grid_for_day_renders_talk_schedule`
- U020-WB-02: `Unit/bo_test_c2/test_U020_draw_grid_for_day.py::test_draw_grid_for_day_returns_none_without_talks`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
