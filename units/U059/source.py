 127 | def draw_dt_line(
 128 |     dt,
 129 |     is_tick,
 130 |     starting_events,
 131 |     running_events,
 132 |     ending_events,
 133 |     rooms,
 134 |     col_width,
 135 |     cards_by_id,
 136 | ):
 137 |     line_parts = [f"{dt:%H:%M} --" if is_tick else " " * 8]
 138 |     fill_char = "-" if is_tick else " "
 139 | 
 140 |     room = rooms[0]
 141 |     start, run, end = (starting_events[room], running_events[room], ending_events[room])
 142 | 
 143 |     if start or end:
 144 |         line_parts.append(
 145 |             get_separator(bool(end), bool(start), False, False) + LR * col_width
 146 |         )
 147 |     elif run:
 148 |         line_parts.append(UD + next(cards_by_id[run.pk]))
 149 |     else:
 150 |         line_parts.append(fill_char * (col_width + 1))
 151 | 
 152 |     for loc1, loc2 in pairwise(rooms):
 153 |         start1, run1, end1 = (
 154 |             starting_events[loc1],
 155 |             running_events[loc1],
 156 |             ending_events[loc1],
 157 |         )
 158 |         start2, run2, end2 = (
 159 |             starting_events[loc2],
 160 |             running_events[loc2],
 161 |             ending_events[loc2],
 162 |         )
 163 |         line_parts += get_line_parts(
 164 |             start1, start2, end1, end2, run1, run2, fill_char=fill_char
 165 |         )
 166 |         if run2:
 167 |             line_parts.append(next(cards_by_id[run2.pk]))
 168 |         elif start2 or end2:
 169 |             line_parts.append(LR * col_width)
 170 |         else:
 171 |             line_parts.append(fill_char * col_width)
 172 | 
 173 |     room = rooms[-1]
 174 |     start, run, end = (starting_events[room], running_events[room], ending_events[room])
 175 | 
 176 |     if start or end:
 177 |         line_parts.append(get_separator(False, False, bool(start), bool(end)))
 178 |     elif run:
 179 |         line_parts.append(UD)
 180 |     else:
 181 |         line_parts.append(fill_char)
 182 |     return "".join(line_parts)
