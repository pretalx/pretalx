# U221 · `ReviewForm.clean`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/forms/review.py`](../../../../src/pretalx/submission/interfaces/forms/review.py) dòng 328–345 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 11 nút, E = 13 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 13 − 11 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_submission_forms_review_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_forms_review_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
328      def clean(self):
329          cleaned_data = super().clean()
330  
331          selected_scores = []
332          for category in self.categories:
333              key = f"score_{category.id}"
334              score = cleaned_data.get(key)
335              if score not in ("", "-", None):
336                  selected_scores.append(score)
337              if score == "-":
338                  cleaned_data[key] = ""
339  
340          try:
341              validate_review_scores_present(self.event, selected_scores)
342          except ValidationError as exc:
343              self.add_error(None, exc)
344  
345          return cleaned_data
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L329–331: cleaned_data = super().clean() … selected_scores = []"]
  B2{"L332: for category in self.categories"}
  B3{"L333–335: if score not in ('', '-', None)"}
  B4["L336: selected_scores.append(score)"]
  B5{"L337: if score == '-'"}
  B6["L338: cleaned_data[key] = #quot;#quot;"]
  B7["L340–341: try: … validate_review_scores_presen…"]
  B8["L342–343: except ValidationError as exc: … self.add_error(None, exc)"]
  B9["L345: return cleaned_data"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B7
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- Sai --> B2
  B5 -- Đúng --> B6
  B6 --> B2
  B7 --> B9
  B8 --> B9
  B9 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L332→L333 (lặp) | U221-WB-01 |
| 2 | L332→L340 (thoát vòng lặp) | U221-WB-01 |
| 3 | L335→L336 (Đúng) | U221-WB-01 |
| 4 | L335→L337 (Sai) | U221-WB-01 |
| 5 | L337→L332 (Sai) | U221-WB-01 |
| 6 | L337→L338 (Đúng) | U221-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U221-WB-01 | Kịch bản dựng trong test: review form clean collects scores and normalizes dash | assert captured == {"event": "event", "selected": ["5"]}; assert result["score_2"] == ""; assert form.errors == {} | L332→L333 (lặp); L332→L340 (thoát vòng lặp); L335→L336 (Đúng); L335→L337 (Sai); L337→L332 (Sai); L337→L338 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U221-WB-01: `Unit/whitebox/test_submission_forms_review_units.py::test_review_form_clean_collects_scores_and_normalizes_dash`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
