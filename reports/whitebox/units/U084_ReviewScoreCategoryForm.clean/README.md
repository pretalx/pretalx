# U084 · `ReviewScoreCategoryForm.clean`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/forms/review.py`](../../../../src/pretalx/submission/interfaces/forms/review.py) dòng 196–219 |
| Độ phức tạp Radon (CC) | 12 |
| CFG | N = 9 nút, E = 11 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 11 − 9 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 2 |
| File test | [`test_U084_ReviewScoreCategoryForm_clean.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U084_ReviewScoreCategoryForm_clean.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
196      def clean(self):
197          cleaned_data = super().clean()
198          unlabelled = {
199              f"value_{label_id}"
200              for label_id in self.new_label_ids
201              if not cleaned_data.get(f"label_{label_id}")
202          }
203          values = {
204              name: value
205              for name, value in cleaned_data.items()
206              if name.startswith("value_")
207              and value is not None
208              and name not in unlabelled
209          }
210          duplicates = {
211              value for value, count in Counter(values.values()).items() if count > 1
212          }
213          if duplicates:
214              error = _("A score cannot be used twice in the same review category.")
215              for field_name, value in values.items():
216                  if value in duplicates:
217                      self.add_error(field_name, error)
218              self.add_error(None, error)
219          return cleaned_data
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L197–213: if duplicates"}
  B2["L214: error = _(#quot;A score cannot be used twice in the same review …"]
  B3{"L215: for (field_name, value) in values.items()"}
  B4{"L216: if value in duplicates"}
  B5["L217: self.add_error(field_name, error)"]
  B6["L218: self.add_error(None, error)"]
  B7["L219: return cleaned_data"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B7
  B2 --> B3
  B3 -- lặp --> B4
  B3 -- thoát vòng lặp --> B6
  B4 -- Sai --> B3
  B4 -- Đúng --> B5
  B5 --> B3
  B6 --> B7
  B7 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L213→L214 (Đúng) | U084-WB-01 |
| 2 | L213→L219 (Sai) | U084-WB-02 |
| 3 | L215→L216 (lặp) | U084-WB-01 |
| 4 | L215→L218 (thoát vòng lặp) | U084-WB-01 |
| 5 | L216→L215 (Sai) | U084-WB-01 |
| 6 | L216→L217 (Đúng) | U084-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U084-WB-01 | Kịch bản dựng trong test: review score category form clean flags duplicate values | assert "value_1" in form.errors; assert "value_2" in form.errors; assert "value_3" not in form.errors; … (+1 assert) | L213→L214 (Đúng); L215→L216 (lặp); L215→L218 (thoát vòng lặp); L216→L215 (Sai); L216→L217 (Đúng) | Pass |
| U084-WB-02 | Kịch bản dựng trong test: review score category form clean ignores unlabelled and none | assert result["value_1"] == 1; assert form.errors == {} | L213→L219 (Sai) | Pass |

Test tương ứng (pytest node id):

- U084-WB-01: `Unit/bo_test_c2/test_U084_ReviewScoreCategoryForm_clean.py::test_review_score_category_form_clean_flags_duplicate_values`
- U084-WB-02: `Unit/bo_test_c2/test_U084_ReviewScoreCategoryForm_clean.py::test_review_score_category_form_clean_ignores_unlabelled_and_none`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
