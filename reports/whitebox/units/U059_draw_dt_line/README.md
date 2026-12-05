# U059 · `draw_dt_line`

**Đã phủ đủ C2: 14/14 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/agenda/views/ascii.py`](../../../../src/pretalx/agenda/views/ascii.py) dòng 127–182 |
| Độ phức tạp Radon (CC) | 13 |
| CFG | N = 19 nút, E = 25 cạnh |
| V(G) = số quyết định + 1 | 7 + 1 = 8 (= E − N + 2 = 25 − 19 + 2) |
| Nhánh C2 | 14/14 |
| Số test case | 4 |
| File test | [`test_U020_draw_grid_for_day.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U020_draw_grid_for_day.py), [`test_U059_draw_dt_line.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U059_draw_dt_line.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
127  def draw_dt_line(
128      dt,
129      is_tick,
130      starting_events,
131      running_events,
132      ending_events,
133      rooms,
134      col_width,
135      cards_by_id,
136  ):
137      line_parts = [f"{dt:%H:%M} --" if is_tick else " " * 8]
138      fill_char = "-" if is_tick else " "
139  
140      room = rooms[0]
141      start, run, end = (starting_events[room], running_events[room], ending_events[room])
142  
143      if start or end:
144          line_parts.append(
145              get_separator(bool(end), bool(start), False, False) + LR * col_width
146          )
147      elif run:
148          line_parts.append(UD + next(cards_by_id[run.pk]))
149      else:
150          line_parts.append(fill_char * (col_width + 1))
151  
152      for loc1, loc2 in pairwise(rooms):
153          start1, run1, end1 = (
154              starting_events[loc1],
155              running_events[loc1],
156              ending_events[loc1],
157          )
158          start2, run2, end2 = (
159              starting_events[loc2],
160              running_events[loc2],
161              ending_events[loc2],
162          )
163          line_parts += get_line_parts(
164              start1, start2, end1, end2, run1, run2, fill_char=fill_char
165          )
166          if run2:
167              line_parts.append(next(cards_by_id[run2.pk]))
168          elif start2 or end2:
169              line_parts.append(LR * col_width)
170          else:
171              line_parts.append(fill_char * col_width)
172  
173      room = rooms[-1]
174      start, run, end = (starting_events[room], running_events[room], ending_events[room])
175  
176      if start or end:
177          line_parts.append(get_separator(False, False, bool(start), bool(end)))
178      elif run:
179          line_parts.append(UD)
180      else:
181          line_parts.append(fill_char)
182      return "".join(line_parts)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L137–143: if start or end"}
  B2["L144: line_parts.append("]
  B3{"L147: if run"}
  B4["L148: line_parts.append(UD + next(cards_by_id[run.pk]))"]
  B5["L150: line_parts.append(fill_char * (col_width + 1))"]
  B6{"L152: for (loc1, loc2) in pairwise(rooms)"}
  B7{"L153–166: if run2"}
  B8["L167: line_parts.append(next(cards_by_id[run2.pk]))"]
  B9{"L168: if start2 or end2"}
  B10["L169: line_parts.append(LR * col_width)"]
  B11["L171: line_parts.append(fill_char * col_width)"]
  B12{"L173–176: if start or end"}
  B13["L177: line_parts.append(get_separator(False, False, bool(start), …"]
  B14{"L178: if run"}
  B15["L179: line_parts.append(UD)"]
  B16["L181: line_parts.append(fill_char)"]
  B17["L182: return #quot;#quot;.join(line_parts)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B6
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B6
  B5 --> B6
  B6 -- lặp --> B7
  B6 -- thoát vòng lặp --> B12
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B6
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B6
  B11 --> B6
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B17
  B14 -- Đúng --> B15
  B14 -- Sai --> B16
  B15 --> B17
  B16 --> B17
  B17 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L143→L144 (Đúng) | U059-WB-03 |
| 2 | L143→L147 (Sai) | U059-WB-03, U059-WB-02, U059-WB-04, U059-WB-01 |
| 3 | L147→L148 (Đúng) | U059-WB-03, U059-WB-02, U059-WB-01 |
| 4 | L147→L150 (Sai) | U059-WB-04 |
| 5 | L152→L153 (lặp) | U059-WB-02, U059-WB-01 |
| 6 | L152→L173 (thoát vòng lặp) | U059-WB-03, U059-WB-02, U059-WB-04, U059-WB-01 |
| 7 | L166→L167 (Đúng) | U059-WB-02 |
| 8 | L166→L168 (Sai) | U059-WB-02, U059-WB-01 |
| 9 | L168→L169 (Đúng) | U059-WB-02 |
| 10 | L168→L171 (Sai) | U059-WB-01 |
| 11 | L176→L177 (Đúng) | U059-WB-03, U059-WB-02 |
| 12 | L176→L178 (Sai) | U059-WB-03, U059-WB-04, U059-WB-01 |
| 13 | L178→L179 (Đúng) | U059-WB-03 |
| 14 | L178→L181 (Sai) | U059-WB-04, U059-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U059-WB-01 | Kịch bản dựng trong test: fills idle middle room | assert "CARD" in result; assert " " * 4 in result | L143→L147 (Sai); L147→L148 (Đúng); L152→L153 (lặp); L152→L173 (thoát vòng lặp); L166→L168 (Sai); L168→L171 (Sai); L176→L178 (Sai); L178→L181 (Sai) | Pass |
| U059-WB-02 | Kịch bản dựng trong test: handles running and ending events in other rooms | assert "FIRST" in result; assert "SECOND" in result | L143→L147 (Sai); L147→L148 (Đúng); L152→L153 (lặp); L152→L173 (thoát vòng lặp); L166→L167 (Đúng); L166→L168 (Sai); L168→L169 (Đúng); L176→L177 (Đúng) | Pass |
| U059-WB-03 | Kịch bản dựng trong test: draw grid for day renders talk schedule | assert "Room" in result; assert "10:00" in result; assert "Talk" in result | L143→L144 (Đúng); L143→L147 (Sai); L147→L148 (Đúng); L152→L173 (thoát vòng lặp); L176→L177 (Đúng); L176→L178 (Sai); L178→L179 (Đúng) | Pass |
| U059-WB-04 | is_tick=False; starting=False; running=False; ending=False | assert result.startswith("10:00 --" if is_tick else " " * 8); assert "CARD" in result; assert result.endswith(" " * 5) | L143→L147 (Sai); L147→L150 (Sai); L152→L173 (thoát vòng lặp); L176→L178 (Sai); L178→L181 (Sai) | Pass |

Test tương ứng (pytest node id):

- U059-WB-01: `Unit/bo_test_c2/test_U059_draw_dt_line.py::test_draw_dt_line_fills_idle_middle_room`
- U059-WB-02: `Unit/bo_test_c2/test_U059_draw_dt_line.py::test_draw_dt_line_handles_running_and_ending_events_in_other_rooms`
- U059-WB-03: `Unit/bo_test_c2/test_U020_draw_grid_for_day.py::test_draw_grid_for_day_renders_talk_schedule`
- U059-WB-04: `Unit/bo_test_c2/test_U059_draw_dt_line.py::test_draw_dt_line_single_room_states[False-False-False-False]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
