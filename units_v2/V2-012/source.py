  41 | def talk_card(talk, col_width):
  42 |     empty_line = " " * col_width
  43 |     text_width = col_width - 4
  44 |     titlelines = textwrap.wrap(
  45 |         strip_control_characters(
  46 |             talk.submission.title if talk.submission else str(talk.description)
  47 |         ),
  48 |         text_width,
  49 |     )
  50 |     height = talk.duration // 5 - 1
  51 |     yielded_lines = 0
  52 | 
  53 |     max_title_lines = 1 if height <= 5 else height - 4
  54 |     if len(titlelines) > max_title_lines:
  55 |         titlelines, remainder = (
  56 |             titlelines[:max_title_lines],
  57 |             titlelines[max_title_lines:],
  58 |         )
  59 |         last_line = titlelines[-1] + " " + " ".join(remainder)
  60 |         titlelines[-1] = last_line[: text_width - 1] + "…"
  61 | 
  62 |     height_after_title = height - len(titlelines)
  63 |     join_speaker_and_locale = height_after_title <= 3 and talk.submission
  64 |     speaker_str = (
  65 |         strip_control_characters(talk.submission.display_speaker_names)
  66 |         if talk.submission
  67 |         else ""
  68 |     )
  69 |     cutoff = (text_width - 4) if join_speaker_and_locale else text_width
  70 |     speaker_str = (
  71 |         speaker_str[: cutoff - 1] + "…" if len(speaker_str) > cutoff else speaker_str
  72 |     )
  73 | 
  74 |     if height > 4:
  75 |         yield empty_line
  76 |         yielded_lines += 1
  77 |     for line in titlelines:
  78 |         yield f"  \033[1m{line:<{text_width}}\033[0m  "
  79 |         yielded_lines += 1
  80 |     if height_after_title > 2:
  81 |         yield empty_line
  82 |         yielded_lines += 1
  83 |     if speaker_str:
  84 |         if join_speaker_and_locale:
  85 |             yield (
  86 |                 f"  \033[33m{speaker_str:<{text_width - 4}}\033[0m"
  87 |                 f"  \033[38;5;246m{talk.submission.content_locale:<2}\033[0m  "
  88 |             )
  89 |             yielded_lines += 1
  90 |         else:
  91 |             yield f"  \033[33m{speaker_str:<{text_width}}\033[0m  "
  92 |             yielded_lines += 1
  93 |             if height_after_title > 4:
  94 |                 yield empty_line
  95 |                 yielded_lines += 1
  96 |             yield (
  97 |                 " " * (text_width - 2)
  98 |                 + f"  \033[38;5;246m{talk.submission.content_locale}\033[0m  "
  99 |             )
 100 |             yielded_lines += 1
 101 |     elif talk.submission:
 102 |         yield (
 103 |             " " * (text_width - 2)
 104 |             + f"  \033[38;5;246m{talk.submission.content_locale}\033[0m  "
 105 |         )
 106 |         yielded_lines += 1
 107 |     for __ in repeat(None, height - yielded_lines + 1):
 108 |         yield empty_line
