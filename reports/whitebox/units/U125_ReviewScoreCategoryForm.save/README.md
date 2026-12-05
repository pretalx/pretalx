# U125 · `ReviewScoreCategoryForm.save`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/forms/review.py`](../../../../src/pretalx/submission/interfaces/forms/review.py) dòng 221–239 |
| Độ phức tạp Radon (CC) | 9 |
| CFG | N = 12 nút, E = 16 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 16 − 12 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 1 |
| File test | [`test_U125_ReviewScoreCategoryForm_save.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U125_ReviewScoreCategoryForm_save.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
221      def save(self, *args, **kwargs):
222          instance = super().save(*args, **kwargs)
223          for score in self.label_fields:
224              score_id = score["score"].id
225              if any(f"_{score_id}" in changed for changed in self.changed_data):
226                  value = self.cleaned_data.get(f"value_{score_id}")
227                  label = self.cleaned_data.get(f"label_{score_id}")
228                  if value is None or value == "":
229                      score["score"].delete()
230                  else:
231                      score["score"].value = value
232                      score["score"].label = label
233                      score["score"].save()
234          for score in self.new_label_ids:
235              value = self.cleaned_data.get(f"value_{score}")
236              label = self.cleaned_data.get(f"label_{score}")
237              if (value is not None) and label:
238                  ReviewScore.objects.create(category=instance, value=value, label=label)
239          return instance
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L222: instance = super().save(*args, **kwargs)"]
  B2{"L223: for score in self.label_fields"}
  B3{"L224–225: if any((f'_{score_id}' in changed for changed in self.chang…"}
  B4{"L226–228: if value is None or value == ''"}
  B5["L229: score[#quot;score#quot;].delete()"]
  B6["L231–233: score[#quot;score#quot;].valu… … score[#quot;score#quot;].save…"]
  B7{"L234: for score in self.new_label_ids"}
  B8{"L235–237: if value is not None and label"}
  B9["L238: ReviewScore.objects.create(category=instance, value=value, …"]
  B10["L239: return instance"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B7
  B3 -- Sai --> B2
  B3 -- Đúng --> B4
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> B2
  B6 --> B2
  B7 -- lặp --> B8
  B7 -- thoát vòng lặp --> B10
  B8 -- Sai --> B7
  B8 -- Đúng --> B9
  B9 --> B7
  B10 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L223→L224 (lặp) | U125-WB-01 |
| 2 | L223→L234 (thoát vòng lặp) | U125-WB-01 |
| 3 | L225→L223 (Sai) | U125-WB-01 |
| 4 | L225→L226 (Đúng) | U125-WB-01 |
| 5 | L228→L229 (Đúng) | U125-WB-01 |
| 6 | L228→L231 (Sai) | U125-WB-01 |
| 7 | L234→L235 (lặp) | U125-WB-01 |
| 8 | L234→L239 (thoát vòng lặp) | U125-WB-01 |
| 9 | L237→L234 (Sai) | U125-WB-01 |
| 10 | L237→L238 (Đúng) | U125-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U125-WB-01 | Kịch bản dựng trong test: review score category form save updates deletes and creates | assert instance == "saved-cat"; assert deleted == [2]; assert saved == [(3, 4, "Four")]; … (+1 assert) | L223→L224 (lặp); L223→L234 (thoát vòng lặp); L225→L223 (Sai); L225→L226 (Đúng); L228→L229 (Đúng); L228→L231 (Sai); L234→L235 (lặp); L234→L239 (thoát vòng lặp); L237→L234 (Sai); L237→L238 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U125-WB-01: `Unit/bo_test_c2/test_U125_ReviewScoreCategoryForm_save.py::test_review_score_category_form_save_updates_deletes_and_creates`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
