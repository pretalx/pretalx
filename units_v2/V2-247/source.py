 168 |     def build_cfp_stage(self):
 169 |         """Targeting 53-85 total submissions, with at least some speakers with
 170 |         double submissions and some with multiple speakers.
 171 | 
 172 |         Submissions are distributed across the submission timeline in a
 173 |         realistic fashion.
 174 |         """
 175 |         target_talk_submissions = self.fake.random_int(min=40, max=65)
 176 |         target_workshop_submissions = self.fake.random_int(min=13, max=20)
 177 |         total_submissions = target_talk_submissions + target_workshop_submissions
 178 |         target_speaker_count = self.fake.random_int(
 179 |             min=int(total_submissions / 1.8), max=int(total_submissions / 1.1)
 180 |         )
 181 |         speakers = [self.build_speaker() for _ in range(target_speaker_count)]
 182 |         for _ in range(total_submissions - target_speaker_count):
 183 |             speakers.append(random.choice(speakers))  # noqa: S311  -- test data
 184 | 
 185 |         max_submission_time = min(now(), self.event.cfp.deadline)
 186 |         submission_times = [
 187 |             self.fake.date_time_between_dates(
 188 |                 datetime_start=max_submission_time - dt.timedelta(days=20),
 189 |                 datetime_end=max_submission_time - dt.timedelta(days=7),
 190 |             )
 191 |             for _ in range(int(total_submissions / 10))
 192 |         ]
 193 |         submission_times.extend(
 194 |             self.fake.date_time_between_dates(
 195 |                 datetime_start=max_submission_time - dt.timedelta(days=7),
 196 |                 datetime_end=max_submission_time - dt.timedelta(days=3),
 197 |             )
 198 |             for _ in range(int(total_submissions / 20))
 199 |         )
 200 |         submission_times.extend(
 201 |             self.fake.date_time_between_dates(
 202 |                 datetime_start=max_submission_time - dt.timedelta(days=3),
 203 |                 datetime_end=max_submission_time - dt.timedelta(days=1),
 204 |             )
 205 |             for _ in range(int(total_submissions / 20))
 206 |         )
 207 |         while len(submission_times) < total_submissions:
 208 |             submission_times.append(
 209 |                 self.fake.date_time_between_dates(
 210 |                     datetime_start=max_submission_time - dt.timedelta(days=1),
 211 |                     datetime_end=max_submission_time,
 212 |                 )
 213 |             )
 214 |         talk = self.event.submission_types.get(name__iexact="talk")
 215 |         workshop = self.event.submission_types.get(name__iexact="workshop")
 216 |         submission_types = [workshop for _ in range(target_workshop_submissions)] + [
 217 |             talk for _ in range(target_talk_submissions)
 218 |         ]
 219 |         random.shuffle(submission_types)
 220 |         submissions = [
 221 |             self.build_submission(speaker, submission_type, submission_time)
 222 |             for speaker, submission_type, submission_time in zip(
 223 |                 speakers, submission_types, submission_times, strict=False
 224 |             )
 225 |         ]
 226 |         for _ in range(self.fake.random_int(min=5, max=15)):
 227 |             submission = random.choice(submissions)  # noqa: S311  -- test data
 228 |             speaker = random.choice(speakers)  # noqa: S311  -- test data
 229 |             submission.speakers.add(speaker)
