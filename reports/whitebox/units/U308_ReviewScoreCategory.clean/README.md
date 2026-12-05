# U308 · `ReviewScoreCategory.clean`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/models/review.py`](../../../../src/pretalx/submission/models/review.py) dòng 60–65 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 4 nút, E = 4 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 4 − 4 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U308_ReviewScoreCategory_clean.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U308_ReviewScoreCategory_clean.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
60      def clean(self):
61          super().clean()
62          if self.is_independent and not self._state.adding:
63              # The remaining-non-independent check only matters when an existing
64              # category is being flipped to independent.
65              validate_non_independent_category_remains(self)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L61–62: if self.is_independent and (not self._state.adding)"}
  B2["L65: validate_non_independent_category_remains(self)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> EXIT
  B2 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L62→L65 (Đúng) | U308-WB-02 |
| 2 | L62→thoát hàm (Sai) | U308-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U308-WB-01 | is_independent=False; adding=False | expected_calls=0 ¦ assert len(calls) == expected_calls; assert calls[0] is category | L62→thoát hàm (Sai) | Pass |
| U308-WB-02 | is_independent=True; adding=False | expected_calls=1 ¦ assert len(calls) == expected_calls; assert calls[0] is category | L62→L65 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U308-WB-01: `Unit/bo_test_c2/test_U308_ReviewScoreCategory_clean.py::test_review_score_category_clean_branches[False-False-0]`
- U308-WB-02: `Unit/bo_test_c2/test_U308_ReviewScoreCategory_clean.py::test_review_score_category_clean_branches[True-False-1]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
