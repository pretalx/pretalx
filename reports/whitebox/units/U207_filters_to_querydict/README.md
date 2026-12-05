# U207 · `filters_to_querydict`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/export.py`](../../../../src/pretalx/common/tables/export.py) dòng 366–373 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 8 nút, E = 9 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 9 − 8 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 1 |
| File test | [`test_U207_filters_to_querydict.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U207_filters_to_querydict.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
366  def filters_to_querydict(filters):
367      data = QueryDict(mutable=True)
368      for param, values in (filters or {}).items():
369          if isinstance(values, (list, tuple)):
370              data.setlist(param, [str(value) for value in values])
371          else:
372              data[param] = str(values)
373      return data
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L367: data = QueryDict(mutable=True)"]
  B2{"L368: for (param, values) in (filters or {}).items()"}
  B3{"L369: if isinstance(values, (list, tuple))"}
  B4["L370: data.setlist(param, [str(value) for value in values])"]
  B5["L372: data[param] = str(values)"]
  B6["L373: return data"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B6
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B2
  B5 --> B2
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L368→L369 (lặp) | U207-WB-01 |
| 2 | L368→L373 (thoát vòng lặp) | U207-WB-01 |
| 3 | L369→L370 (Đúng) | U207-WB-01 |
| 4 | L369→L372 (Sai) | U207-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U207-WB-01 | Dựng trong test_filters_to_querydict() | assert dict(empty) == {}; assert qd.getlist("state") == ["accepted", "confirmed"]; assert qd["q"] == "123" | L368→L369 (lặp); L368→L373 (thoát vòng lặp); L369→L370 (Đúng); L369→L372 (Sai) | Pass |

Test tương ứng (pytest node id):

- U207-WB-01: `Unit/bo_test_c2/test_U207_filters_to_querydict.py::test_filters_to_querydict`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
