# U205 · `TableExport.config`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 8/8 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/models/exports.py`](../../../../src/pretalx/common/models/exports.py) dòng 65–73 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_common_models_exports_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_models_exports_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
64      @property
65      def config(self):
66          return {
67              "table": self.table,
68              "columns": list(self.columns or []),
69              "ordering": list(self.ordering or []),
70              "filters": dict(self.filters or {}),
71              "serializer": self.serializer,
72              "serializer_options": dict(self.serializer_options or {}),
73          }
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L66: return {"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `self.columns` (L68) | toán hạng or | Đúng: U205-WB-02 | Sai: U205-WB-01 |
| 2 | `self.ordering` (L69) | toán hạng or | Đúng: U205-WB-02 | Sai: U205-WB-01 |
| 3 | `self.filters` (L70) | toán hạng or | Đúng: U205-WB-02 | Sai: U205-WB-01 |
| 4 | `self.serializer_options` (L72) | toán hạng or | Đúng: U205-WB-02 | Sai: U205-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U205-WB-01 | Kịch bản dựng trong test: table export config defaults falsy collections | assert TableExport.config.fget(instance) == { "table": "speakers", "columns": [], "ordering": [], "filters": {}, "serializer": None, "serializer_options": {}, } | self.columns = Sai; self.ordering = Sai; self.filters = Sai; self.serializer_options = Sai | Pass |
| U205-WB-02 | Kịch bản dựng trong test: table export config returns copied populated fields | assert result == { "table": "submissions", "columns": ["code", "title"], "ordering": ["-created"], "filters": {"state": "accepted"}, "serializer": "csv", "serializer_options": {"delimiter": ";"}, }; assert result["filters"] is not instance.filters; assert result["serializer_options"] is not instanc… | self.columns = Đúng; self.ordering = Đúng; self.filters = Đúng; self.serializer_options = Đúng | Pass |

Test tương ứng (pytest node id):

- U205-WB-01: `Unit/whitebox/test_common_models_exports_units.py::test_table_export_config_defaults_falsy_collections`
- U205-WB-02: `Unit/whitebox/test_common_models_exports_units.py::test_table_export_config_returns_copied_populated_fields`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
