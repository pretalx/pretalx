# U370 · `QuestionView.target_tables`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/cfp.py`](../../../../src/pretalx/orga/views/cfp.py) dòng 250–251 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 1 |
| File test | [`test_U370_QuestionView_target_tables.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U370_QuestionView_target_tables.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
249      @cached_property
250      def target_tables(self):
251          return {slug: self._build_table(slug) for slug in self.list_target_slugs}
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L251: return {slug: self._build_table(slug) for slug in self.list…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `for slug in self.list_target_slugs` (L251) | vòng lặp for | lặp: U370-WB-01 | thoát: U370-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U370-WB-01 | Kịch bản dựng trong test: question view target tables | assert view.target_tables == { "submission": "table-submission", "speaker": "table-speaker", } | for slug in self.list_target_slugs = lặp; for slug in self.list_target_slugs = thoát | Pass |

Test tương ứng (pytest node id):

- U370-WB-01: `Unit/bo_test_c2/test_U370_QuestionView_target_tables.py::test_question_view_target_tables`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
