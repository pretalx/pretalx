# U367 · `ReviewTable._raw_score`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/tables/submission.py`](../../../../src/pretalx/orga/tables/submission.py) dòng 506–507 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U367_ReviewTable__raw_score.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U367_ReviewTable__raw_score.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
506      def _raw_score(self, value):
507          return None if value is None else Decimal(f"{value:.1f}")
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L507: return None if value is None else Decimal(f#quot;{value:.1f}#quot;)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `value is None` (L507) | biểu thức ba ngôi | Đúng: U367-WB-02 | Sai: U367-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U367-WB-01 | value=4.26 | expected=Decimal('4.3') ¦ assert table._raw_score(value) == expected | value is None = Sai | Pass |
| U367-WB-02 | value=None | expected=None ¦ assert table._raw_score(value) == expected | value is None = Đúng | Pass |

Test tương ứng (pytest node id):

- U367-WB-01: `Unit/bo_test_c2/test_U367_ReviewTable__raw_score.py::test_review_table_raw_score[4.26-expected1]`
- U367-WB-02: `Unit/bo_test_c2/test_U367_ReviewTable__raw_score.py::test_review_table_raw_score[None-None]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
