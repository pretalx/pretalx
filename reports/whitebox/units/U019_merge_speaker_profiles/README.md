# U019 · `merge_speaker_profiles`

**Đã phủ đủ C2: 28/28 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/domain/profile.py`](../../../../src/pretalx/person/domain/profile.py) dòng 172–244 |
| Độ phức tạp Radon (CC) | 20 |
| CFG | N = 35 nút, E = 48 cạnh |
| V(G) = số quyết định + 1 | 14 + 1 = 15 (= E − N + 2 = 48 − 35 + 2) |
| Nhánh C2 | 28/28 |
| Số test case | 3 |
| File test | [`test_U019_merge_speaker_profiles.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U019_merge_speaker_profiles.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
171  @transaction.atomic
172  def merge_speaker_profiles(merged, survivor, *, choices, user=None):
173      log_data = {"merged_code": merged.code, "choices": dict(choices)}
174  
175      for field in MERGE_PROFILE_FIELDS:
176          if choices.get(field) == "merged":
177              setattr(survivor, field, getattr(merged, field))
178  
179      if merged.internal_notes:
180          log_data["internal_notes_merged"] = True
181          if survivor.internal_notes:
182              survivor.internal_notes = (
183                  f"{survivor.internal_notes}\n\n{merged.internal_notes}"
184              )
185          else:
186              survivor.internal_notes = merged.internal_notes
187      if merged.has_arrived and not survivor.has_arrived:
188          survivor.has_arrived = True
189          log_data["has_arrived_merged"] = True
190  
191      discarded_picture = merged.profile_picture
192      if choices.get("picture") == "merged" and merged.profile_picture:
193          discarded_picture = survivor.profile_picture
194          survivor.profile_picture = merged.profile_picture
195          merged.profile_picture = None
196          merged.save(update_fields=["profile_picture"])
197          adopt_profile_picture(survivor, survivor.user)
198      if discarded_picture:
199          # Bump the timestamp so the regular file cleanup picks it up.
200          discarded_picture.save(update_fields=["updated"])
201  
202      if choices.get("availability") == "merged":
203          survivor.availabilities.all().delete()
204          merged.availabilities.update(person=survivor)
205      else:
206          merged.availabilities.all().delete()
207  
208      survivor_answers = {
209          answer.question_id: answer
210          for answer in survivor.answers.select_related("question", "speaker__event")
211      }
212      for answer in merged.answers.select_related("question", "speaker__event"):
213          choice = choices.get(f"question_{answer.question_id}")
214          existing = survivor_answers.get(answer.question_id)
215          if choice == "merged" or (choice is None and existing is None):
216              if existing:
217                  existing.delete()
218              answer.speaker = survivor
219              answer.save(update_fields=["speaker"])
220          else:
221              answer.delete()
222  
223      survivor_submissions = set(
224          SpeakerRole.objects.filter(speaker=survivor).values_list(
225              "submission_id", flat=True
226          )
227      )
228      for role in SpeakerRole.objects.filter(speaker=merged):
229          if role.submission_id in survivor_submissions:
230              role.delete()
231          else:
232              role.speaker = survivor
233              role.save(update_fields=["speaker"])
234  
235      merged.feedback.update(speaker=survivor)
236  
237      for mail in merged.mails.all():
238          mail.to_speakers.add(survivor)
239          mail.to_speakers.remove(merged)
240  
241      merged.delete()
242      survivor.save()
243      survivor.log_action("pretalx.speaker.merge", person=user, data=log_data)
244      return survivor
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L173: log_data = {#quot;merged_code#quot;: merged.code, #quot;choices#quot;: dict(cho…"]
  B2{"L175: for field in MERGE_PROFILE_FIELDS"}
  B3{"L176: if choices.get(field) == 'merged'"}
  B4["L177: setattr(survivor, field, getattr(merged, field))"]
  B5{"L179: if merged.internal_notes"}
  B6{"L180–181: if survivor.internal_notes"}
  B7["L182: survivor.internal_notes = ("]
  B8["L186: survivor.internal_notes = merged.internal_notes"]
  B9{"L187: if merged.has_arrived and (not survivor.has_arrived)"}
  B10["L188–189: survivor.has_arrived = True … log_data[#quot;has_arrived_me…"]
  B11{"L191–192: if choices.get('picture') == 'merged' and merged.profile_pi…"}
  B12["L193–197: discarded_picture = survivor.… … adopt_profile_picture(survivo…"]
  B13{"L198: if discarded_picture"}
  B14["L200: discarded_picture.save(update_fields=[#quot;updated#quot;])"]
  B15{"L202: if choices.get('availability') == 'merged'"}
  B16["L203–204: survivor.availabilities.all()… … merged.availabilities.update(…"]
  B17["L206: merged.availabilities.all().delete()"]
  B18["L208: survivor_answers = {"]
  B19{"L212: for answer in merged.answers.select_related('question', 'sp…"}
  B20{"L213–215: if choice == 'merged' or (choice is None and existing is No…"}
  B21{"L216: if existing"}
  B22["L217: existing.delete()"]
  B23["L218–219: answer.speaker = survivor … answer.save(update_fields=[#q…"]
  B24["L221: answer.delete()"]
  B25["L223: survivor_submissions = set("]
  B26{"L228: for role in SpeakerRole.objects.filter(speaker=merged)"}
  B27{"L229: if role.submission_id in survivor_submissions"}
  B28["L230: role.delete()"]
  B29["L232–233: role.speaker = survivor … role.save(update_fields=[#quo…"]
  B30["L235: merged.feedback.update(speaker=survivor)"]
  B31{"L237: for mail in merged.mails.all()"}
  B32["L238–239: mail.to_speakers.add(survivor) … mail.to_speakers.remove(merge…"]
  B33["L241–244: merged.delete() … return survivor"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B5
  B3 -- Sai --> B2
  B3 -- Đúng --> B4
  B4 --> B2
  B5 -- Đúng --> B6
  B5 -- Sai --> B9
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B9
  B8 --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B11
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B13
  B13 -- Đúng --> B14
  B13 -- Sai --> B15
  B14 --> B15
  B15 -- Đúng --> B16
  B15 -- Sai --> B17
  B16 --> B18
  B17 --> B18
  B18 --> B19
  B19 -- lặp --> B20
  B19 -- thoát vòng lặp --> B25
  B20 -- Đúng --> B21
  B20 -- Sai --> B24
  B21 -- Đúng --> B22
  B21 -- Sai --> B23
  B22 --> B23
  B23 --> B19
  B24 --> B19
  B25 --> B26
  B26 -- lặp --> B27
  B26 -- thoát vòng lặp --> B30
  B27 -- Đúng --> B28
  B27 -- Sai --> B29
  B28 --> B26
  B29 --> B26
  B30 --> B31
  B31 -- lặp --> B32
  B31 -- thoát vòng lặp --> B33
  B32 --> B31
  B33 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L175→L176 (lặp) | U019-WB-02, U019-WB-03, U019-WB-01 |
| 2 | L175→L179 (thoát vòng lặp) | U019-WB-02, U019-WB-03, U019-WB-01 |
| 3 | L176→L175 (Sai) | U019-WB-02, U019-WB-03, U019-WB-01 |
| 4 | L176→L177 (Đúng) | U019-WB-01 |
| 5 | L179→L180 (Đúng) | U019-WB-02, U019-WB-01 |
| 6 | L179→L187 (Sai) | U019-WB-03 |
| 7 | L181→L182 (Đúng) | U019-WB-01 |
| 8 | L181→L186 (Sai) | U019-WB-02 |
| 9 | L187→L188 (Đúng) | U019-WB-01 |
| 10 | L187→L191 (Sai) | U019-WB-02, U019-WB-03 |
| 11 | L192→L193 (Đúng) | U019-WB-01 |
| 12 | L192→L198 (Sai) | U019-WB-02, U019-WB-03 |
| 13 | L198→L200 (Đúng) | U019-WB-03, U019-WB-01 |
| 14 | L198→L202 (Sai) | U019-WB-02 |
| 15 | L202→L203 (Đúng) | U019-WB-01 |
| 16 | L202→L206 (Sai) | U019-WB-02, U019-WB-03 |
| 17 | L212→L213 (lặp) | U019-WB-02, U019-WB-01 |
| 18 | L212→L223 (thoát vòng lặp) | U019-WB-02, U019-WB-03, U019-WB-01 |
| 19 | L215→L216 (Đúng) | U019-WB-02, U019-WB-01 |
| 20 | L215→L221 (Sai) | U019-WB-01 |
| 21 | L216→L217 (Đúng) | U019-WB-01 |
| 22 | L216→L218 (Sai) | U019-WB-02, U019-WB-01 |
| 23 | L228→L229 (lặp) | U019-WB-01 |
| 24 | L228→L235 (thoát vòng lặp) | U019-WB-02, U019-WB-03, U019-WB-01 |
| 25 | L229→L230 (Đúng) | U019-WB-01 |
| 26 | L229→L232 (Sai) | U019-WB-01 |
| 27 | L237→L238 (lặp) | U019-WB-01 |
| 28 | L237→L241 (thoát vòng lặp) | U019-WB-02, U019-WB-03, U019-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U019-WB-01 | Kịch bản dựng trong test: merges fields picture availability answers roles and mails | assert result is survivor; assert survivor.name == "Merged Name"; assert survivor.biography == "Survivor Bio"; … (+26 assert) | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L176→L177 (Đúng); L179→L180 (Đúng); L181→L182 (Đúng); L187→L188 (Đúng); L192→L193 (Đúng); L198→L200 (Đúng); L202→L203 (Đúng); L212→L213 (lặp); L212→L223 (thoát vòng lặp); L215→L216 (Đúng); L215→L221 (Sai); L216→L217 (Đúng); L216→L218 (Sai); L228→L229 (lặp); L228→L235 (thoát vòng lặp); L229→L230 (Đúng); L229→L232 (Sai); L237→L238 (lặp); L237→L241 (thoát vòng lặp) | Pass |
| U019-WB-02 | Kịch bản dựng trong test: handles survivor defaults and empty relations | assert survivor.internal_notes == "Only merged note"; assert survivor.has_arrived is False; assert merged.availabilities.deleted is True; … (+2 assert) | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L179→L180 (Đúng); L181→L186 (Sai); L187→L191 (Sai); L192→L198 (Sai); L198→L202 (Sai); L202→L206 (Sai); L212→L213 (lặp); L212→L223 (thoát vòng lặp); L215→L216 (Đúng); L216→L218 (Sai); L228→L235 (thoát vòng lặp); L237→L241 (thoát vòng lặp) | Pass |
| U019-WB-03 | Kịch bản dựng trong test: without notes or merged picture | assert survivor.internal_notes == ""; assert merged_pic.saved_fields == [["updated"]]; assert "has_arrived_merged" not in survivor.logged[0][1]["data"]; … (+1 assert) | L175→L176 (lặp); L175→L179 (thoát vòng lặp); L176→L175 (Sai); L179→L187 (Sai); L187→L191 (Sai); L192→L198 (Sai); L198→L200 (Đúng); L202→L206 (Sai); L212→L223 (thoát vòng lặp); L228→L235 (thoát vòng lặp); L237→L241 (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U019-WB-01: `Unit/bo_test_c2/test_U019_merge_speaker_profiles.py::test_merge_speaker_profiles_merges_fields_picture_availability_answers_roles_and_mails`
- U019-WB-02: `Unit/bo_test_c2/test_U019_merge_speaker_profiles.py::test_merge_speaker_profiles_handles_survivor_defaults_and_empty_relations`
- U019-WB-03: `Unit/bo_test_c2/test_U019_merge_speaker_profiles.py::test_merge_speaker_profiles_without_notes_or_merged_picture`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
