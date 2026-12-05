# U394 · `ResourcesFilter.filter`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/filters.py`](../../../../src/pretalx/submission/interfaces/filters.py) dòng 392–396 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U394_ResourcesFilter_filter.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U394_ResourcesFilter_filter.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
392      def filter(self, qs, value):
393          active = Resource.objects.filter(
394              active_resource_filter(), submission=OuterRef("pk")
395          )
396          return qs.filter(Exists(active) if value else ~Exists(active))
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L393–396: active = Resource.objects.fil… … return qs.filter(Exists(activ…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `value` (L396) | biểu thức ba ngôi | Đúng: U394-WB-02 | Sai: U394-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U394-WB-01 | value=False | assert result is qs; assert "submission" in captured["kwargs"]; assert isinstance(query, Exists); … (+2 assert) | value = Sai | Pass |
| U394-WB-02 | value=True | assert result is qs; assert "submission" in captured["kwargs"]; assert isinstance(query, Exists); … (+2 assert) | value = Đúng | Pass |

Test tương ứng (pytest node id):

- U394-WB-01: `Unit/bo_test_c2/test_U394_ResourcesFilter_filter.py::test_resources_filter_applies_exists_or_negated_exists[False]`
- U394-WB-02: `Unit/bo_test_c2/test_U394_ResourcesFilter_filter.py::test_resources_filter_applies_exists_or_negated_exists[True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
