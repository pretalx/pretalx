# U226 · `TiebreakerOrderingFilter.get_ordering`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/filters/ordering.py`](../../../../src/pretalx/api/filters/ordering.py) dòng 11–18 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U226_TiebreakerOrderingFilter_get_ordering.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U226_TiebreakerOrderingFilter_get_ordering.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
11      def get_ordering(self, request, queryset, view):
12          ordering = list(super().get_ordering(request, queryset, view) or ())
13          opts = queryset.model._meta
14          if not {"pk", opts.pk.name, opts.pk.attname} & {
15              field.lstrip("-") for field in ordering
16          }:
17              ordering.append("pk")
18          return ordering
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L12–14: if not {'pk', opts.pk.name, opts.pk.attname} & {field.lstri…"}
  B2["L17: ordering.append(#quot;pk#quot;)"]
  B3["L18: return ordering"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L14→L17 (Đúng) | U226-WB-01 |
| 2 | L14→L18 (Sai) | U226-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U226-WB-01 | super_ordering=None; pk_name='id'; pk_attname='id' | expected=['pk'] ¦ assert result == expected | L14→L17 (Đúng) | Pass |
| U226-WB-02 | super_ordering=['-pk']; pk_name='id'; pk_attname='id' | expected=['-pk'] ¦ assert result == expected | L14→L18 (Sai) | Pass |

Test tương ứng (pytest node id):

- U226-WB-01: `Unit/bo_test_c2/test_U226_TiebreakerOrderingFilter_get_ordering.py::test_tiebreaker_ordering_filter_get_ordering[None-id-id-expected0]`
- U226-WB-02: `Unit/bo_test_c2/test_U226_TiebreakerOrderingFilter_get_ordering.py::test_tiebreaker_ordering_filter_get_ordering[super_ordering2-id-id-expected2]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
