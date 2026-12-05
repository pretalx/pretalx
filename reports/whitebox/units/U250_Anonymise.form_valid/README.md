# U250 · `Anonymise.form_valid`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/submission.py`](../../../../src/pretalx/orga/views/submission.py) dòng 888–897 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 8 nút, E = 9 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 9 − 8 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 2 |
| File test | [`test_orga_views_submission_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_orga_views_submission_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
888      def form_valid(self, form):
889          if self.object.is_anonymised:
890              message = _("The anonymisation has been updated.")
891          else:
892              message = _("This proposal is now marked as anonymised.")
893          form.save()
894          messages.success(self.request, message)
895          if self.request.POST.get("action", "save") == "next" and self.next_unanonymised:
896              return redirect(self.next_unanonymised.orga_urls.anonymise)
897          return redirect(self.object.orga_urls.anonymise)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L889: if self.object.is_anonymised"}
  B2["L890: message = _(#quot;The anonymisation has been updated.#quot;)"]
  B3["L892: message = _(#quot;This proposal is now marked as anonymised.#quot;)"]
  B4{"L893–895: if self.request.POST.get('action', 'save') == 'next' and se…"}
  B5["L896: return redirect(self.next_unanonymised.orga_urls.anonymise)"]
  B6["L897: return redirect(self.object.orga_urls.anonymise)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B4
  B3 --> B4
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> EXIT
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L889→L890 (Đúng) | U250-WB-02 |
| 2 | L889→L892 (Sai) | U250-WB-01 |
| 3 | L895→L896 (Đúng) | U250-WB-02 |
| 4 | L895→L897 (Sai) | U250-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U250-WB-01 | Kịch bản dựng trong test: marks anonymised and redirects to self | assert saved == [True]; assert "marked as anonymised" in success_msgs[0].lower(); assert response.status_code == 302; … (+1 assert) | L889→L892 (Sai); L895→L897 (Sai) | Pass |
| U250-WB-02 | Kịch bản dựng trong test: updates and redirects to next | assert saved == [True]; assert "updated" in success_msgs[0].lower(); assert response.status_code == 302; … (+1 assert) | L889→L890 (Đúng); L895→L896 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U250-WB-01: `Unit/whitebox/test_orga_views_submission_units.py::test_anonymise_form_valid_marks_anonymised_and_redirects_to_self`
- U250-WB-02: `Unit/whitebox/test_orga_views_submission_units.py::test_anonymise_form_valid_updates_and_redirects_to_next`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
