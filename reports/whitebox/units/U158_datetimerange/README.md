# U158 · `datetimerange`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/templatetags/datetimerange.py`](../../../../src/pretalx/common/templatetags/datetimerange.py) dòng 49–74 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 10 nút, E = 12 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 12 − 10 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 4 |
| File test | [`test_common_tt_datetimerange_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_tt_datetimerange_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
48  @register.filter()
49  def datetimerange(start: datetime, end: datetime):
50      if not start and not end:
51          return ""
52      if not end:
53          return render_time(start, "SHORT_DATETIME_FORMAT")
54      tz = get_current_timezone()
55      start = start.astimezone(tz)
56      end = end.astimezone(tz)
57      if start.year == end.year and start.month == end.month and start.day == end.day:
58          start_format = format_html(
59              "{} {}",
60              date_filter(start, "SHORT_DATE_FORMAT"),
61              render_time(start, "TIME_FORMAT"),
62          )
63          end_format = render_time(end, "TIME_FORMAT")
64          separator = "–"
65      else:
66          start_format = render_time(start, "SHORT_DATETIME_FORMAT")
67          end_format = render_time(end, "SHORT_DATETIME_FORMAT")
68          separator = " – "
69      return format_html(
70          '<span class="timerange-block">{}{}{}</span>',
71          start_format,
72          separator,
73          end_format,
74      )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L50: if not start and (not end)"}
  B2["L51: return #quot;#quot;"]
  B3{"L52: if not end"}
  B4["L53: return render_time(start, #quot;SHORT_DATETIME_FORMAT#quot;)"]
  B5{"L54–57: if start.year == end.year and start.month == end.month and …"}
  B6["L58–64: start_format = format_html( … separator = #quot;–#quot;"]
  B7["L66–68: start_format = render_time(st… … separator = #quot; – #quot;"]
  B8["L69: return format_html("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B8
  B7 --> B8
  B8 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L50→L51 (Đúng) | U158-WB-03 |
| 2 | L50→L52 (Sai) | U158-WB-02, U158-WB-01, U158-WB-04 |
| 3 | L52→L53 (Đúng) | U158-WB-02 |
| 4 | L52→L54 (Sai) | U158-WB-01, U158-WB-04 |
| 5 | L57→L58 (Đúng) | U158-WB-04 |
| 6 | L57→L66 (Sai) | U158-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U158-WB-01 | end=datetime.datetime(2025, 5, 2, 12, 0, tzinfo=datetime.timezone.utc) | assert '<span class="timerange-block">' in result; assert "</time> – <time " in result | L50→L52 (Sai); L52→L54 (Sai); L57→L66 (Sai) | Pass |
| U158-WB-02 | Kịch bản dựng trong test: renders single time when end missing | assert result.startswith("<time "); assert 'class="timerange-block"' not in result | L50→L52 (Sai); L52→L53 (Đúng) | Pass |
| U158-WB-03 | Kịch bản dựng trong test: returns empty when both missing | assert datetimerange(None, None) == "" | L50→L51 (Đúng) | Pass |
| U158-WB-04 | Kịch bản dựng trong test: same day uses en dash without spaces | assert '<span class="timerange-block">' in result; assert "</time>–<time " in result | L50→L52 (Sai); L52→L54 (Sai); L57→L58 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U158-WB-01: `Unit/whitebox/test_common_tt_datetimerange_units.py::test_datetimerange_different_day_uses_spaced_en_dash[end0]`
- U158-WB-02: `Unit/whitebox/test_common_tt_datetimerange_units.py::test_datetimerange_renders_single_time_when_end_missing`
- U158-WB-03: `Unit/whitebox/test_common_tt_datetimerange_units.py::test_datetimerange_returns_empty_when_both_missing`
- U158-WB-04: `Unit/whitebox/test_common_tt_datetimerange_units.py::test_datetimerange_same_day_uses_en_dash_without_spaces`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
