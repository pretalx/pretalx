 111 | def get_line_parts(start1, start2, end1, end2, run1, run2, fill_char):
 112 |     start_end = [end2, start2, start1, end1]
 113 |     result = []
 114 |     if run1 and (start2 or end2):
 115 |         result.append("├")
 116 |     elif run2 and (start1 or end1):
 117 |         result.append("┤")
 118 |     elif any(start_end):
 119 |         result.append(get_separator(*map(bool, start_end)))
 120 |     elif run1 or run2:
 121 |         result.append(UD)
 122 |     else:
 123 |         result.append(fill_char)
 124 |     return result
