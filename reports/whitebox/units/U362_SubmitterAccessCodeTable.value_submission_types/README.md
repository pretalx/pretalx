# U362 · `SubmitterAccessCodeTable.value_submission_types`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/tables/cfp.py`](../../../../src/pretalx/orga/tables/cfp.py) dòng 83–86 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 1 |
| File test | [`test_U362_SubmitterAccessCodeTable_value_submission_types.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U362_SubmitterAccessCodeTable_value_submission_types.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
83      def value_submission_types(self, record):
84          return [
85              submission_type.name for submission_type in record.submission_types.all()
86          ]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L84: return ["]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `for submission_type in record.submission_types.all()` (L85) | vòng lặp for | lặp: U362-WB-01 | thoát: U362-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U362-WB-01 | submission_types=[namespace(name='Talk'), namespace(name='Workshop')] | expected=['Talk', 'Workshop'] ¦ assert table.value_submission_types(record) == expected | for submission_type in record.submission_types.al… = lặp; for submission_type in record.submission_types.al… = thoát | Pass |

Test tương ứng (pytest node id):

- U362-WB-01: `Unit/bo_test_c2/test_U362_SubmitterAccessCodeTable_value_submission_types.py::test_submitter_access_code_table_value_submission_types[submission_types0-expected0]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
