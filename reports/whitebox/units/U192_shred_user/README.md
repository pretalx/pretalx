# U192 · `shred_user`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/domain/user.py`](../../../../src/pretalx/person/domain/user.py) dòng 105–131 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 8 nút, E = 9 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 9 − 8 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 2 |
| File test | [`test_person_domain_user_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_person_domain_user_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
104  @transaction.atomic
105  def shred_user(user):
106      """Delete ``user`` outright. Refuses if the user still has
107      submissions, answers or team memberships — call ``deactivate_user``
108      in that case."""
109      with scopes_disabled():
110          if (
111              Submission.all_objects.filter(speakers__user=user).exists()
112              or user.teams.exists()
113              # We use two separate queries here for performance reasons:
114              # Q(…) | Q(…) would run an expensive index-less join first
115              # before cutting it with a LIMIT 1
116              or Answer.objects.filter(speaker__user=user).exists()
117              or Answer.objects.filter(submission__speakers__user=user).exists()
118          ):
119              raise UserDeletionError(
120                  f"Cannot delete user <{user.email}> because they have submissions, answers, or teams. Please deactivate this user instead."
121              )
122          user.logged_actions().delete()
123          actions_by(user).update(person=None)
124          user.delete_files()
125          for answer in Answer.objects.filter(review__user=user).select_related(
126              "question", "review"
127          ):
128              answer.delete(skip_log=True)  # one by one so we delete answer files too
129          Feedback.objects.filter(speaker__user=user).delete()
130          delete_user_signal.send(None, user=user, db_delete=True)
131          user.delete()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L109–110: if Submission.all_objects.filter(speakers__user=user).exist…"}
  B2["L119: raise UserDeletionError("]
  B3["L122–124: user.logged_actions().delete() … user.delete_files()"]
  B4{"L125: for answer in Answer.objects.filter(review__user=user).sele…"}
  B5["L128: answer.delete(skip_log=True) # one by one so we delete answ…"]
  B6["L129–131: Feedback.objects.filter(speak… … user.delete()"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> B4
  B4 -- lặp --> B5
  B4 -- thoát vòng lặp --> B6
  B5 --> B4
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L110→L119 (Đúng) | U192-WB-02 |
| 2 | L110→L122 (Sai) | U192-WB-01 |
| 3 | L125→L128 (lặp) | U192-WB-01 |
| 4 | L125→L129 (thoát vòng lặp) | U192-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U192-WB-01 | Kịch bản dựng trong test: deletes actions files review answers feedback and user | assert events == [ ("logged_actions_delete",), ("actions_by_update", {"person": None}), ("delete_files",), ("answer_delete", 1, {"skip_log": True}), ("answer_delete", 2, {"skip_log": True}), ("feedback_delete", {"speaker__user": user}), ("signal", None, {"user": user, "db_delete": True}), ("user_de… | L110→L122 (Sai); L125→L128 (lặp); L125→L129 (thoát vòng lặp) | Pass |
| U192-WB-02 | has_submission=False; has_teams=False; has_speaker_answer=False; has_submission_answer=True | ném UserDeletionError | L110→L119 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U192-WB-01: `Unit/whitebox/test_person_domain_user_units.py::test_shred_user_deletes_actions_files_review_answers_feedback_and_user`
- U192-WB-02: `Unit/whitebox/test_person_domain_user_units.py::test_shred_user_raises_when_user_has_linked_records[False-False-False-True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
