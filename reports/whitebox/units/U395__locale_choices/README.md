# U395 · `_locale_choices`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/filters.py`](../../../../src/pretalx/submission/interfaces/filters.py) dòng 406–411 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 1 |
| File test | [`test_submission_filters_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_filters_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
406  def _locale_choices(bound):
407      counts = submission_field_counts(_scoped_submissions(bound), "content_locale")
408      return [
409          FilterChoice(code, name, count=counts.get(code, 0))
410          for code, name in bound.event.named_content_locales
411      ]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L407–408: counts = submission_field_cou… … return ["]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `for code, name in bound.event.named_content_locales` (L410) | vòng lặp for | lặp: U395-WB-01 | thoát: U395-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U395-WB-01 | named_locales=[('en', 'English'), ('de', 'German')]; counts={'en': 3} | expected=[('en', 3), ('de', 0)] ¦ assert [(c.value, c.count) for c in choices] == expected | for code, name in bound.event.named_content_local… = lặp; for code, name in bound.event.named_content_local… = thoát | Pass |

Test tương ứng (pytest node id):

- U395-WB-01: `Unit/whitebox/test_submission_filters_units.py::test_locale_choices_maps_counts[named_locales0-counts0-expected0]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
