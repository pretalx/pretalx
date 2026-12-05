# U039 · `talk_card`

**Đã phủ đủ C2: 18/18 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/agenda/views/ascii.py`](../../../../src/pretalx/agenda/views/ascii.py) dòng 41–108 |
| Độ phức tạp Radon (CC) | 16 |
| CFG | N = 20 nút, E = 28 cạnh |
| V(G) = số quyết định + 1 | 9 + 1 = 10 (= E − N + 2 = 28 − 20 + 2) |
| Nhánh C2 | 18/18 |
| Số test case | 5 |
| File test | [`test_U039_talk_card.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U039_talk_card.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 41  def talk_card(talk, col_width):
 42      empty_line = " " * col_width
 43      text_width = col_width - 4
 44      titlelines = textwrap.wrap(
 45          strip_control_characters(
 46              talk.submission.title if talk.submission else str(talk.description)
 47          ),
 48          text_width,
 49      )
 50      height = talk.duration // 5 - 1
 51      yielded_lines = 0
 52  
 53      max_title_lines = 1 if height <= 5 else height - 4
 54      if len(titlelines) > max_title_lines:
 55          titlelines, remainder = (
 56              titlelines[:max_title_lines],
 57              titlelines[max_title_lines:],
 58          )
 59          last_line = titlelines[-1] + " " + " ".join(remainder)
 60          titlelines[-1] = last_line[: text_width - 1] + "…"
 61  
 62      height_after_title = height - len(titlelines)
 63      join_speaker_and_locale = height_after_title <= 3 and talk.submission
 64      speaker_str = (
 65          strip_control_characters(talk.submission.display_speaker_names)
 66          if talk.submission
 67          else ""
 68      )
 69      cutoff = (text_width - 4) if join_speaker_and_locale else text_width
 70      speaker_str = (
 71          speaker_str[: cutoff - 1] + "…" if len(speaker_str) > cutoff else speaker_str
 72      )
 73  
 74      if height > 4:
 75          yield empty_line
 76          yielded_lines += 1
 77      for line in titlelines:
 78          yield f"  \033[1m{line:<{text_width}}\033[0m  "
 79          yielded_lines += 1
 80      if height_after_title > 2:
 81          yield empty_line
 82          yielded_lines += 1
 83      if speaker_str:
 84          if join_speaker_and_locale:
 85              yield (
 86                  f"  \033[33m{speaker_str:<{text_width - 4}}\033[0m"
 87                  f"  \033[38;5;246m{talk.submission.content_locale:<2}\033[0m  "
 88              )
 89              yielded_lines += 1
 90          else:
 91              yield f"  \033[33m{speaker_str:<{text_width}}\033[0m  "
 92              yielded_lines += 1
 93              if height_after_title > 4:
 94                  yield empty_line
 95                  yielded_lines += 1
 96              yield (
 97                  " " * (text_width - 2)
 98                  + f"  \033[38;5;246m{talk.submission.content_locale}\033[0m  "
 99              )
100              yielded_lines += 1
101      elif talk.submission:
102          yield (
103              " " * (text_width - 2)
104              + f"  \033[38;5;246m{talk.submission.content_locale}\033[0m  "
105          )
106          yielded_lines += 1
107      for __ in repeat(None, height - yielded_lines + 1):
108          yield empty_line
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L42–54: if len(titlelines) #gt; max_title_lines"}
  B2["L55–60: titlelines, remainder = ( … titlelines[-1] = last_line[: …"]
  B3{"L62–74: if height #gt; 4"}
  B4["L75–76: yield empty_line … yielded_lines += 1"]
  B5{"L77: for line in titlelines"}
  B6["L78–79: yield f#quot; \033[1m{line:#l… … yielded_lines += 1"]
  B7{"L80: if height_after_title #gt; 2"}
  B8["L81–82: yield empty_line … yielded_lines += 1"]
  B9{"L83: if speaker_str"}
  B10{"L84: if join_speaker_and_locale"}
  B11["L85–89: yield ( … yielded_lines += 1"]
  B12{"L91–93: if height_after_title #gt; 4"}
  B13["L94–95: yield empty_line … yielded_lines += 1"]
  B14["L96–100: yield ( … yielded_lines += 1"]
  B15{"L101: if talk.submission"}
  B16["L102–106: yield ( … yielded_lines += 1"]
  B17{"L107: for __ in repeat(None, height - yielded_lines + 1)"}
  B18["L108: yield empty_line"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- lặp --> B6
  B5 -- thoát vòng lặp --> B7
  B6 --> B5
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> B15
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> B17
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B14
  B14 --> B17
  B15 -- Đúng --> B16
  B15 -- Sai --> B17
  B16 --> B17
  B17 -- lặp --> B18
  B17 -- thoát vòng lặp --> EXIT
  B18 --> B17
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L54→L55 (Đúng) | U039-WB-02 |
| 2 | L54→L62 (Sai) | U039-WB-01, U039-WB-05, U039-WB-04, U039-WB-03 |
| 3 | L74→L75 (Đúng) | U039-WB-01, U039-WB-04 |
| 4 | L74→L77 (Sai) | U039-WB-05, U039-WB-03, U039-WB-02 |
| 5 | L77→L78 (lặp) | U039-WB-01, U039-WB-05, U039-WB-04, U039-WB-03, U039-WB-02 |
| 6 | L77→L80 (thoát vòng lặp) | U039-WB-01, U039-WB-05, U039-WB-04, U039-WB-03, U039-WB-02 |
| 7 | L80→L81 (Đúng) | U039-WB-01, U039-WB-04 |
| 8 | L80→L83 (Sai) | U039-WB-05, U039-WB-03, U039-WB-02 |
| 9 | L83→L101 (Sai) | U039-WB-05, U039-WB-02 |
| 10 | L83→L84 (Đúng) | U039-WB-01, U039-WB-04, U039-WB-03 |
| 11 | L84→L85 (Đúng) | U039-WB-03 |
| 12 | L84→L91 (Sai) | U039-WB-01, U039-WB-04 |
| 13 | L93→L94 (Đúng) | U039-WB-01 |
| 14 | L93→L96 (Sai) | U039-WB-04 |
| 15 | L101→L102 (Đúng) | U039-WB-05 |
| 16 | L101→L107 (Sai) | U039-WB-02 |
| 17 | L107→L108 (lặp) | U039-WB-01, U039-WB-05, U039-WB-04, U039-WB-03, U039-WB-02 |
| 18 | L107→thoát hàm (thoát vòng lặp) | U039-WB-01, U039-WB-05, U039-WB-04, U039-WB-03, U039-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U039-WB-01 | Kịch bản dựng trong test: adds spacing on tall card with speaker | assert lines.count(" " * 12) >= 2; assert any("Speaker" in line for line in lines) | L54→L62 (Sai); L74→L75 (Đúng); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L81 (Đúng); L83→L84 (Đúng); L84→L91 (Sai); L93→L94 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |
| U039-WB-02 | Kịch bản dựng trong test: without submission | assert any("Coffee" in line for line in lines); assert " " * 12 in lines | L54→L55 (Đúng); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L101 (Sai); L101→L107 (Sai); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |
| U039-WB-03 | Kịch bản dựng trong test: joins speaker and locale when card is short | assert any("Ale\u2026" in line for line in lines); assert any("en" in line for line in lines) | L54→L62 (Sai); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L84 (Đúng); L84→L85 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |
| U039-WB-04 | Kịch bản dựng trong test: truncates title and speaker | assert any("…" in line for line in lines); assert any("en" in line for line in lines); assert lines[0] == " " * 12 | L54→L62 (Sai); L74→L75 (Đúng); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L81 (Đúng); L83→L84 (Đúng); L84→L91 (Sai); L93→L96 (Sai); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |
| U039-WB-05 | Kịch bản dựng trong test: without speaker still shows locale | assert any("en" in line for line in lines) | L54→L62 (Sai); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L101 (Sai); L101→L102 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U039-WB-01: `Unit/bo_test_c2/test_U039_talk_card.py::test_talk_card_adds_spacing_on_tall_card_with_speaker`
- U039-WB-02: `Unit/bo_test_c2/test_U039_talk_card.py::test_talk_card_without_submission`
- U039-WB-03: `Unit/bo_test_c2/test_U039_talk_card.py::test_talk_card_joins_speaker_and_locale_when_card_is_short`
- U039-WB-04: `Unit/bo_test_c2/test_U039_talk_card.py::test_talk_card_truncates_title_and_speaker`
- U039-WB-05: `Unit/bo_test_c2/test_U039_talk_card.py::test_talk_card_without_speaker_still_shows_locale`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
