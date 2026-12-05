# U013 · `WriteSessionMailForm.clean`

**Đã phủ đủ C2: 24/24 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/interfaces/forms/compose.py`](../../../../src/pretalx/mail/interfaces/forms/compose.py) dòng 169–248 |
| Độ phức tạp Radon (CC) | 24 |
| CFG | N = 29 nút, E = 40 cạnh |
| V(G) = số quyết định + 1 | 12 + 1 = 13 (= E − N + 2 = 40 − 29 + 2) |
| Nhánh C2 | 24/24 |
| Số test case | 4 |
| File test | [`test_U013_WriteSessionMailForm_clean.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U013_WriteSessionMailForm_clean.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
169      def clean(self):
170          cleaned_data = super().clean()
171          added_submissions = cleaned_data.get("submissions")
172          added_speakers = cleaned_data.get("speakers")
173  
174          if not self.has_filters and not added_submissions and not added_speakers:
175              raise forms.ValidationError(
176                  _(
177                      "Please select at least one filter or specific proposals/speakers as recipients."
178                  )
179              )
180  
181          if self.has_filters:
182              submissions = self.filtered_submissions.select_related(
183                  "track", "submission_type"
184              ).with_sorted_speakers()
185          else:
186              submissions = self.event.submissions.none()
187  
188          if added_submissions:
189              specific_submissions = (
190                  self.event.submissions.filter(code__in=added_submissions)
191                  .select_related("track", "submission_type")
192                  .with_sorted_speakers()
193              )
194              submissions = submissions | specific_submissions
195  
196          current_schedule = self.event.current_schedule
197          if current_schedule:
198              submissions = submissions.prefetch_related(
199                  Prefetch(
200                      "slots",
201                      queryset=current_schedule.talks.filter(
202                          is_visible=True
203                      ).select_related("room"),
204                      to_attr="current_schedule_slots",
205                  )
206              )
207  
208          result = []
209          for submission in submissions:
210              submission.event = self.event
211              slots = getattr(submission, "current_schedule_slots", None) or []
212              if slots:
213                  for slot in slots:
214                      result.extend(
215                          {"submission": submission, "slot": slot, "speaker": speaker}
216                          for speaker in submission.sorted_speakers
217                      )
218              else:
219                  result.extend(
220                      {"submission": submission, "speaker": speaker}
221                      for speaker in submission.sorted_speakers
222                  )
223          if added_speakers:
224              result.extend({"speaker": speaker} for speaker in added_speakers)
225  
226          narrowing = cleaned_data.get("managed_recipients")
227          match narrowing:
228              case "exclude":
229                  result = [entry for entry in result if entry["speaker"].user_id]
230              case "only":
231                  result = [entry for entry in result if not entry["speaker"].user_id]
232          self._recipients = result
233  
234          seen = set()
235          self.unreachable_recipients = []
236          for entry in result:
237              speaker = entry["speaker"]
238              if speaker.pk not in seen and not speaker.effective_email:
239                  self.unreachable_recipients.append(speaker)
240              seen.add(speaker.pk)
241  
242          self.submissionless_placeholder_recipients = (
243              self._submissionless_placeholder_recipients(cleaned_data, result)
244          )
245          self.account_link_placeholders, self.account_link_recipients = (
246              self._account_link_warning(cleaned_data, result)
247          )
248          return cleaned_data
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L170–174: if not self.has_filters and (not added_submissions) and (no…"}
  B2["L175: raise forms.ValidationError("]
  B3{"L181: if self.has_filters"}
  B4["L182: submissions = self.filtered_submissions.select_related("]
  B5["L186: submissions = self.event.submissions.none()"]
  B6{"L188: if added_submissions"}
  B7["L189–194: specific_submissions = ( … submissions = submissions | s…"]
  B8{"L196–197: if current_schedule"}
  B9["L198: submissions = submissions.prefetch_related("]
  B10["L208: result = []"]
  B11{"L209: for submission in submissions"}
  B12{"L210–212: if slots"}
  B13{"L213: for slot in slots"}
  B14["L214: result.extend("]
  B15["L219: result.extend("]
  B16{"L223: if added_speakers"}
  B17["L224: result.extend({#quot;speaker#quot;: speaker} for speaker in added_spe…"]
  B18{"L226–228: case 'exclude'"}
  B19["L229: result = [entry for entry in result if entry[#quot;speaker#quot;].use…"]
  B20{"L230: case 'only'"}
  B21["L231: result = [entry for entry in result if not entry[#quot;speaker#quot;]…"]
  B22["L232–235: self._recipients = result … self.unreachable_recipients =…"]
  B23{"L236: for entry in result"}
  B24{"L237–238: if speaker.pk not in seen and (not speaker.effective_email)"}
  B25["L239: self.unreachable_recipients.append(speaker)"]
  B26["L240: seen.add(speaker.pk)"]
  B27["L242–248: self.submissionless_placehold… … return cleaned_data"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B6
  B5 --> B6
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B8
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B10
  B10 --> B11
  B11 -- lặp --> B12
  B11 -- thoát vòng lặp --> B16
  B12 -- Đúng --> B13
  B12 -- Sai --> B15
  B13 -- thoát vòng lặp --> B11
  B13 -- lặp --> B14
  B14 --> B13
  B15 --> B11
  B16 -- Đúng --> B17
  B16 -- Sai --> B18
  B17 --> B18
  B18 -- khớp --> B19
  B18 -- không khớp --> B20
  B19 --> B22
  B20 -- khớp --> B21
  B20 -- không khớp --> B22
  B21 --> B22
  B22 --> B23
  B23 -- lặp --> B24
  B23 -- thoát vòng lặp --> B27
  B24 -- Đúng --> B25
  B24 -- Sai --> B26
  B25 --> B26
  B26 --> B23
  B27 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L174→L175 (Đúng) | U013-WB-04 |
| 2 | L174→L181 (Sai) | U013-WB-02, U013-WB-03, U013-WB-01 |
| 3 | L181→L182 (Đúng) | U013-WB-01 |
| 4 | L181→L186 (Sai) | U013-WB-02, U013-WB-03 |
| 5 | L188→L189 (Đúng) | U013-WB-03, U013-WB-01 |
| 6 | L188→L196 (Sai) | U013-WB-02 |
| 7 | L197→L198 (Đúng) | U013-WB-01 |
| 8 | L197→L208 (Sai) | U013-WB-02, U013-WB-03 |
| 9 | L209→L210 (lặp) | U013-WB-03, U013-WB-01 |
| 10 | L209→L223 (thoát vòng lặp) | U013-WB-02, U013-WB-03, U013-WB-01 |
| 11 | L212→L213 (Đúng) | U013-WB-01 |
| 12 | L212→L219 (Sai) | U013-WB-03, U013-WB-01 |
| 13 | L213→L209 (thoát vòng lặp) | U013-WB-01 |
| 14 | L213→L214 (lặp) | U013-WB-01 |
| 15 | L223→L224 (Đúng) | U013-WB-02, U013-WB-01 |
| 16 | L223→L226 (Sai) | U013-WB-03 |
| 17 | L228→L229 (khớp) | U013-WB-01 |
| 18 | L228→L230 (không khớp) | U013-WB-02, U013-WB-03 |
| 19 | L230→L231 (khớp) | U013-WB-03 |
| 20 | L230→L232 (không khớp) | U013-WB-02 |
| 21 | L236→L237 (lặp) | U013-WB-02, U013-WB-03, U013-WB-01 |
| 22 | L236→L242 (thoát vòng lặp) | U013-WB-02, U013-WB-03, U013-WB-01 |
| 23 | L238→L239 (Đúng) | U013-WB-02, U013-WB-01 |
| 24 | L238→L240 (Sai) | U013-WB-03, U013-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U013-WB-01 | Kịch bản dựng trong test: write session mail form clean filters schedule slots and managed exclude | assert result is form.cleaned_data; assert sub_with_slots.event is form.event; assert sub_without_slots.event is form.event; … (+6 assert) | L174→L181 (Sai); L181→L182 (Đúng); L188→L189 (Đúng); L197→L198 (Đúng); L209→L210 (lặp); L209→L223 (thoát vòng lặp); L212→L213 (Đúng); L212→L219 (Sai); L213→L209 (thoát vòng lặp); L213→L214 (lặp); L223→L224 (Đúng); L228→L229 (khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L239 (Đúng); L238→L240 (Sai) | Pass |
| U013-WB-02 | Kịch bản dựng trong test: write session mail form clean with added speakers only and no narrowing | assert form._recipients == [{"speaker": speaker}]; assert form.unreachable_recipients == [speaker] | L174→L181 (Sai); L181→L186 (Sai); L188→L196 (Sai); L197→L208 (Sai); L209→L223 (thoát vòng lặp); L223→L224 (Đúng); L228→L230 (không khớp); L230→L232 (không khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L239 (Đúng) | Pass |
| U013-WB-03 | Kịch bản dựng trong test: write session mail form clean without filters or schedule and managed only | assert form._recipients == [{"submission": sub, "speaker": managed}]; assert form.unreachable_recipients == [] | L174→L181 (Sai); L181→L186 (Sai); L188→L189 (Đúng); L197→L208 (Sai); L209→L210 (lặp); L209→L223 (thoát vòng lặp); L212→L219 (Sai); L223→L226 (Sai); L228→L230 (không khớp); L230→L231 (khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L240 (Sai) | Pass |
| U013-WB-04 | Kịch bản dựng trong test: write session mail form clean requires filter or explicit recipients | ném forms.ValidationError | L174→L175 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U013-WB-01: `Unit/bo_test_c2/test_U013_WriteSessionMailForm_clean.py::test_write_session_mail_form_clean_filters_schedule_slots_and_managed_exclude`
- U013-WB-02: `Unit/bo_test_c2/test_U013_WriteSessionMailForm_clean.py::test_write_session_mail_form_clean_with_added_speakers_only_and_no_narrowing`
- U013-WB-03: `Unit/bo_test_c2/test_U013_WriteSessionMailForm_clean.py::test_write_session_mail_form_clean_without_filters_or_schedule_and_managed_only`
- U013-WB-04: `Unit/bo_test_c2/test_U013_WriteSessionMailForm_clean.py::test_write_session_mail_form_clean_requires_filter_or_explicit_recipients`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
