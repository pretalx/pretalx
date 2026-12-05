# U337 · `TableFilter.template_name`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/filters.py`](../../../../src/pretalx/common/tables/filters.py) dòng 133–135 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U337_TableFilter_template_name.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U337_TableFilter_template_name.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
132      @property
133      def template_name(self):
134          control = "range" if self.control == RANGE else "widget"
135          return f"common/tables/controls/{control}.html"
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L134–135: control = #quot;range#quot; i… … return f#quot;common/tables/c…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `self.control == RANGE` (L134) | biểu thức ba ngôi | Đúng: U337-WB-02 | Sai: U337-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U337-WB-01 | control='multi' | expected='common/tables/controls/widget.html' ¦ assert table_filter.template_name == expected | self.control == RANGE = Sai | Pass |
| U337-WB-02 | control='range' | expected='common/tables/controls/range.html' ¦ assert table_filter.template_name == expected | self.control == RANGE = Đúng | Pass |

Test tương ứng (pytest node id):

- U337-WB-01: `Unit/bo_test_c2/test_U337_TableFilter_template_name.py::test_table_filter_template_name_by_control[multi-common/tables/controls/widget.html]`
- U337-WB-02: `Unit/bo_test_c2/test_U337_TableFilter_template_name.py::test_table_filter_template_name_by_control[range-common/tables/controls/range.html]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
