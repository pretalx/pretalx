 249 | def draw_ascii_schedule(data, output_format="table"):
 250 |     if output_format == "list":
 251 |         return draw_schedule_list(data)
 252 |     return draw_schedule_grid(data, col_width=20)
