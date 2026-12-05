# U039 · `talk_card` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 41–108)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U039_talk_card.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U039-BB-06 | Biên | talk.duration (phút) -> height=duration//5-1: P1 (biên height=5 (duration=30)) | submission title='Talk', speakers 'Alice', locale 'en' | duration=30, col_width=20 | height=5, max_title_lines=1; height_after_title=4 >3 → speaker và locale ở 2 dòng riêng; tổng số dòng yield = 6 | Đúng như kết quả mong đợi | Pass |
| U039-BB-07 | Biên | số dòng tiêu đề sau wrap (text_width=col_width-4): P1 (biên len title=text_width=16) | duration=30, title='A'*16 | col_width=20 | titlelines giữ 1 dòng nguyên 'AAAAAAAAAAAAAAAA', không có '…' | Đúng như kết quả mong đợi | Pass |
| U039-BB-08 | Biên | độ dài speaker_str so với cutoff: P1 (biên len speaker=cutoff=12 (gộp)) | duration=25, speaker names='ABCDEFGHIJKL' (12) | col_width=20 | speaker_str giữ nguyên 12 ký tự, không '…' | Đúng như kết quả mong đợi | Pass |
| U039-BB-09 | Cận biên | talk.duration (phút) -> height=duration//5-1: P1; height_after_title: P1 (cận biên height=4 (duration=25)) | như trên | duration=25, col_width=20 | height=4: KHÔNG yield dòng trống đầu; height_after_title=3 → speaker+locale gộp 1 dòng '  \033[33mAlice...\033[0m  \033[38;5;246men\033[0m  '; tổng 5 dòng | Đúng như kết quả mong đợi | Pass |
| U039-BB-10 | Cận biên | talk.duration (phút) -> height=duration//5-1: P2 (cận biên height=6 (duration=35)) | title dài 3 dòng sau wrap (text_width=16), speaker 'Alice' | duration=35, col_width=20 | max_title_lines=height-4=2 → tiêu đề bị cắt còn 2 dòng, dòng 2 kết thúc bằng '…' và dài <= 16 ký tự; tổng 7 dòng | Đúng như kết quả mong đợi | Pass |
| U039-BB-11 | Cận biên | số dòng tiêu đề sau wrap (text_width=col_width-4): P2 (cận biên len title=text_width+1=17) | duration=30, title='A'*8+' '+'B'*8 (17 ký tự) | col_width=20 | Wrap thành 2 dòng > max 1 → còn 1 dòng = ('A'*8+' '+'B'*8)[:15]+'…' = 'AAAAAAAA BBBBBB…' | Đúng như kết quả mong đợi | Pass |
| U039-BB-12 | Cận biên | độ dài speaker_str so với cutoff: P2 (cận biên len speaker=cutoff+1=13) | duration=25, speaker names 13 ký tự 'ABCDEFGHIJKLM' | col_width=20 | speaker_str = 11 ký tự đầu + '…' = 'ABCDEFGHIJK…' | Đúng như kết quả mong đợi | Pass |
