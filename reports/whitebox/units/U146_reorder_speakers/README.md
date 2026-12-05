# U146 · `reorder_speakers`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/domain/submission.py`](../../../../src/pretalx/submission/domain/submission.py) dòng 526–550 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 10 nút, E = 12 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 12 − 10 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_submission_domain_submission_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_domain_submission_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
526  def reorder_speakers(submission, *, role_ids, person=None, orga=True):
527      roles = list(submission.speaker_roles.select_related("speaker", "speaker__user"))
528      old_order = "\n".join(f"- {role.speaker.get_display_name()}" for role in roles)
529      role_map = {str(role.pk): role for role in roles}
530  
531      for index, pk in enumerate(role_ids):
532          if pk not in role_map:
533              raise ValueError(f"Unknown speaker role: {pk!r}")
534          role_map[pk].position = index
535      SpeakerRole.objects.bulk_update(role_map.values(), ["position"])
536  
537      new_order = "\n".join(
538          f"- {role_map[pk].speaker.get_display_name()}"
539          for pk in role_ids
540          if pk in role_map
541      )
542      if old_order == new_order:
543          return
544      submission.log_action(
545          "pretalx.submission.speakers.reorder",
546          person=person,
547          orga=orga,
548          old_data={"speakers": old_order},
549          new_data={"speakers": new_order},
550      )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L527–529: roles = list(submission.speak… … role_map = {str(role.pk): rol…"]
  B2{"L531: for (index, pk) in enumerate(role_ids)"}
  B3{"L532: if pk not in role_map"}
  B4["L533: raise ValueError(f#quot;Unknown speaker role: {pk!r}#quot;)"]
  B5["L534: role_map[pk].position = index"]
  B6{"L535–542: if old_order == new_order"}
  B7["L543: return"]
  B8["L544: submission.log_action("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B6
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> B2
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> EXIT
  B8 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L531→L532 (lặp) | U146-WB-01 |
| 2 | L531→L535 (thoát vòng lặp) | U146-WB-01 |
| 3 | L532→L533 (Đúng) | U146-WB-01 |
| 4 | L532→L534 (Sai) | U146-WB-01 |
| 5 | L542→L543 (Đúng) | U146-WB-01 |
| 6 | L542→L544 (Sai) | U146-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U146-WB-01 | Kịch bản dựng trong test: branches | assert logs == []; assert len(bulk_updates) == 1; assert role2.position == 0; … (+4 assert) | L531→L532 (lặp); L531→L535 (thoát vòng lặp); L532→L533 (Đúng); L532→L534 (Sai); L542→L543 (Đúng); L542→L544 (Sai) | Pass |

Test tương ứng (pytest node id):

- U146-WB-01: `Unit/whitebox/test_submission_domain_submission_units.py::test_reorder_speakers_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
