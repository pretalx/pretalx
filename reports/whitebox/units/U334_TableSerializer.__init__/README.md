# U334 · `TableSerializer.__init__`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/export.py`](../../../../src/pretalx/common/tables/export.py) dòng 47–49 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 1 |
| File test | [`test_U334_TableSerializer___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U334_TableSerializer___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
47      def __init__(self, event, options=None):
48          self.event = event
49          self.options = {**self.default_options(event), **(options or {})}
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L48–49: self.event = event … self.options = {**self.defaul…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `options` (L49) | toán hạng or | Đúng: U334-WB-01 | Sai: U334-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U334-WB-01 | Kịch bản dựng trong test: table serializer init merges defaults and options | assert default_ser.event is event; assert default_ser.options["delimiter"] == ","; assert custom_ser.options["delimiter"] == ";" | options = Sai; options = Đúng | Pass |

Test tương ứng (pytest node id):

- U334-WB-01: `Unit/bo_test_c2/test_U334_TableSerializer___init.py::test_table_serializer_init_merges_defaults_and_options`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
