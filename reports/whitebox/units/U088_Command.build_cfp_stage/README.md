# U088 · `Command.build_cfp_stage`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/management/commands/create_test_event.py`](../../../../src/pretalx/common/management/commands/create_test_event.py) dòng 168–229 |
| Độ phức tạp Radon (CC) | 11 |
| CFG | N = 8 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 8 − 8 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_common_cmd_create_test_event_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_cmd_create_test_event_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
168      def build_cfp_stage(self):
169          """Targeting 53-85 total submissions, with at least some speakers with
170          double submissions and some with multiple speakers.
171  
172          Submissions are distributed across the submission timeline in a
173          realistic fashion.
174          """
175          target_talk_submissions = self.fake.random_int(min=40, max=65)
176          target_workshop_submissions = self.fake.random_int(min=13, max=20)
177          total_submissions = target_talk_submissions + target_workshop_submissions
178          target_speaker_count = self.fake.random_int(
179              min=int(total_submissions / 1.8), max=int(total_submissions / 1.1)
180          )
181          speakers = [self.build_speaker() for _ in range(target_speaker_count)]
182          for _ in range(total_submissions - target_speaker_count):
183              speakers.append(random.choice(speakers))  # noqa: S311  -- test data
184  
185          max_submission_time = min(now(), self.event.cfp.deadline)
186          submission_times = [
187              self.fake.date_time_between_dates(
188                  datetime_start=max_submission_time - dt.timedelta(days=20),
189                  datetime_end=max_submission_time - dt.timedelta(days=7),
190              )
191              for _ in range(int(total_submissions / 10))
192          ]
193          submission_times.extend(
194              self.fake.date_time_between_dates(
195                  datetime_start=max_submission_time - dt.timedelta(days=7),
196                  datetime_end=max_submission_time - dt.timedelta(days=3),
197              )
198              for _ in range(int(total_submissions / 20))
199          )
200          submission_times.extend(
201              self.fake.date_time_between_dates(
202                  datetime_start=max_submission_time - dt.timedelta(days=3),
203                  datetime_end=max_submission_time - dt.timedelta(days=1),
204              )
205              for _ in range(int(total_submissions / 20))
206          )
207          while len(submission_times) < total_submissions:
208              submission_times.append(
209                  self.fake.date_time_between_dates(
210                      datetime_start=max_submission_time - dt.timedelta(days=1),
211                      datetime_end=max_submission_time,
212                  )
213              )
214          talk = self.event.submission_types.get(name__iexact="talk")
215          workshop = self.event.submission_types.get(name__iexact="workshop")
216          submission_types = [workshop for _ in range(target_workshop_submissions)] + [
217              talk for _ in range(target_talk_submissions)
218          ]
219          random.shuffle(submission_types)
220          submissions = [
221              self.build_submission(speaker, submission_type, submission_time)
222              for speaker, submission_type, submission_time in zip(
223                  speakers, submission_types, submission_times, strict=False
224              )
225          ]
226          for _ in range(self.fake.random_int(min=5, max=15)):
227              submission = random.choice(submissions)  # noqa: S311  -- test data
228              speaker = random.choice(speakers)  # noqa: S311  -- test data
229              submission.speakers.add(speaker)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L175–200: target_talk_submissions = sel… … submission_times.extend("]
  B2{"L207: while len(submission_times) #lt; total_submissions"}
  B3["L208: submission_times.append("]
  B4["L214–220: talk = self.event.submission_… … submissions = ["]
  B5["L226: for _ in range(self.fake.random_int(min=5, max=15)):"]
  B6["L229: submission.speakers.add(speaker)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> B2
  B4 --> B5
  B5 --> EXIT
  B6 --> B5
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L207→L208 (Đúng) | U088-WB-01 |
| 2 | L207→L214 (Sai) | U088-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U088-WB-01 | Kịch bản dựng trong test: creates submissions and adds extra speakers | assert len(created_submissions) == 53; assert len(added_speakers) == 5; assert all( sub.submission_time >= fixed_now - timedelta(days=20) for sub in created_submissions ) | L207→L208 (Đúng); L207→L214 (Sai) | Pass |

Test tương ứng (pytest node id):

- U088-WB-01: `Unit/whitebox/test_common_cmd_create_test_event_units.py::test_build_cfp_stage_creates_submissions_and_adds_extra_speakers`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
