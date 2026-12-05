# U377 · `BulkReview._build_row`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/review.py`](../../../../src/pretalx/orga/views/review.py) dòng 300–308 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 1 |
| File test | [`test_U377_BulkReview__build_row.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U377_BulkReview__build_row.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
300      def _build_row(self, submission, form, state="initial"):
301          return {
302              "submission": submission,
303              "form": form,
304              "score_fields": [
305                  form.get_score_field(category) for category in self.categories
306              ],
307              "state": state,
308          }
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L301: return {"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `for category in self.categories` (L305) | vòng lặp for | lặp: U377-WB-01 | thoát: U377-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U377-WB-01 | Kịch bản dựng trong test: bulk review build row | assert row == { "submission": submission, "form": form, "score_fields": ["field-c1", "field-c2"], "state": "saved", } | for category in self.categories = lặp; for category in self.categories = thoát | Pass |

Test tương ứng (pytest node id):

- U377-WB-01: `Unit/bo_test_c2/test_U377_BulkReview__build_row.py::test_bulk_review_build_row`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
