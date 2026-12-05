# U361 · `SubmitterAccessCodeTable.render_maximum_uses`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/tables/cfp.py`](../../../../src/pretalx/orga/tables/cfp.py) dòng 77–78 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U361_SubmitterAccessCodeTable_render_maximum_uses.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U361_SubmitterAccessCodeTable_render_maximum_uses.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
77      def render_maximum_uses(self, record):
78          return record.maximum_uses or "∞"
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L78: return record.maximum_uses or #quot;∞#quot;"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `record.maximum_uses` (L78) | toán hạng or | Đúng: U361-WB-02 | Sai: U361-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U361-WB-01 | maximum_uses=0 | expected='∞' ¦ assert table.render_maximum_uses(record) == expected | record.maximum_uses = Sai | Pass |
| U361-WB-02 | maximum_uses=5 | expected=5 ¦ assert table.render_maximum_uses(record) == expected | record.maximum_uses = Đúng | Pass |

Test tương ứng (pytest node id):

- U361-WB-01: `Unit/bo_test_c2/test_U361_SubmitterAccessCodeTable_render_maximum_uses.py::test_submitter_access_code_table_render_maximum_uses[0-\u221e]`
- U361-WB-02: `Unit/bo_test_c2/test_U361_SubmitterAccessCodeTable_render_maximum_uses.py::test_submitter_access_code_table_render_maximum_uses[5-5]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
