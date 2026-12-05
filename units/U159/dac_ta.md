### U159 `daterange_es`
`common/text/daterange.py:37-59` · hàm · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `date_from`, `date_to` | tham số | `date` | cùng ngày; cùng tháng khác ngày; cùng năm khác tháng; khác năm |
| ngôn ngữ hiện tại | môi trường | — | tiếng Tây Ban Nha (tên tháng) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Cùng ngày | Ngày theo `DATE_FORMAT` |
| Cùng tháng | `"<d1> - <d2> de <Tháng> de <năm>"` |
| Cùng năm, khác tháng | `"<d1> de <Tháng1> - <d2> de <Tháng2> de <năm>"` |
| Khác năm | `""` |
