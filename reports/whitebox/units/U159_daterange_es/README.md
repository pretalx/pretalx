# U159 · `daterange_es`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/text/daterange.py`](../../../../src/pretalx/common/text/daterange.py) dòng 37–59 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 9 nút, E = 11 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 11 − 9 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 4 |
| File test | [`test_common_text_daterange_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_text_daterange_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
37  def daterange_es(date_from, date_to):
38      if (
39          date_from.year == date_to.year
40          and date_from.month == date_to.month
41          and date_from.day == date_to.day
42      ):
43          return "{}".format(_date(date_from, "DATE_FORMAT"))
44      if date_from.year == date_to.year and date_from.month == date_to.month:
45          return "{} - {} de {} de {}".format(
46              _date(date_from, "j"),
47              _date(date_to, "j"),
48              _date(date_to, "F"),
49              _date(date_to, "Y"),
50          )
51      if date_from.year == date_to.year:
52          return "{} de {} - {} de {} de {}".format(
53              _date(date_from, "j"),
54              _date(date_from, "F"),
55              _date(date_to, "j"),
56              _date(date_to, "F"),
57              _date(date_to, "Y"),
58          )
59      return ""
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L38: if date_from.year == date_to.year and date_from.month == da…"}
  B2["L43: return #quot;{}#quot;.format(_date(date_from, #quot;DATE_FORMAT#quot;))"]
  B3{"L44: if date_from.year == date_to.year and date_from.month == da…"}
  B4["L45: return #quot;{} - {} de {} de {}#quot;.format("]
  B5{"L51: if date_from.year == date_to.year"}
  B6["L52: return #quot;{} de {} - {} de {} de {}#quot;.format("]
  B7["L59: return #quot;#quot;"]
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
  B6 --> EXIT
  B7 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L38→L43 (Đúng) | U159-WB-02 |
| 2 | L38→L44 (Sai) | U159-WB-04, U159-WB-01, U159-WB-03 |
| 3 | L44→L45 (Đúng) | U159-WB-03 |
| 4 | L44→L51 (Sai) | U159-WB-04, U159-WB-01 |
| 5 | L51→L52 (Đúng) | U159-WB-04 |
| 6 | L51→L59 (Sai) | U159-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U159-WB-01 | Kịch bản dựng trong test: different year | assert daterange_es(date(2025, 12, 31), date(2026, 1, 2)) == "" | L38→L44 (Sai); L44→L51 (Sai); L51→L59 (Sai) | Pass |
| U159-WB-02 | Kịch bản dựng trong test: same day | assert result == "2025-05-10:DATE_FORMAT" | L38→L43 (Đúng) | Pass |
| U159-WB-03 | Kịch bản dựng trong test: same month | assert result == "10 - 12 de May de 2025" | L38→L44 (Sai); L44→L45 (Đúng) | Pass |
| U159-WB-04 | Kịch bản dựng trong test: same year different month | assert result == "30 de May - 2 de June de 2025" | L38→L44 (Sai); L44→L51 (Sai); L51→L52 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U159-WB-01: `Unit/whitebox/test_common_text_daterange_units.py::test_daterange_es_different_year`
- U159-WB-02: `Unit/whitebox/test_common_text_daterange_units.py::test_daterange_es_same_day`
- U159-WB-03: `Unit/whitebox/test_common_text_daterange_units.py::test_daterange_es_same_month`
- U159-WB-04: `Unit/whitebox/test_common_text_daterange_units.py::test_daterange_es_same_year_different_month`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
