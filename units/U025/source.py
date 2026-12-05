 137 | def missing_questions_for_speaker(*, speaker, submissions, questions):
 138 |     """Questions a speaker hasn't fully answered for submissions."""
 139 |     speaker_submissions = list(submissions.filter(speakers=speaker))
 140 |     submission_questions = [
 141 |         q for q in questions if q.target == QuestionTarget.SUBMISSION
 142 |     ]
 143 |     speaker_questions = [
 144 |         q
 145 |         for q in questions
 146 |         if q.target == QuestionTarget.SPEAKER
 147 |         and question_applies_to_any_submission(q, speaker_submissions)
 148 |     ]
 149 | 
 150 |     missing = []
 151 |     if submission_questions and speaker_submissions:
 152 |         answers_by_pair = {
 153 |             (a.question_id, a.submission_id): a
 154 |             for a in Answer.objects.filter(
 155 |                 question__in=submission_questions, submission__in=speaker_submissions
 156 |             )
 157 |             .select_related("question")
 158 |             .prefetch_related("options")
 159 |         }
 160 |         for question in submission_questions:
 161 |             for submission in speaker_submissions:
 162 |                 if not question_applies_to_submission(question, submission):
 163 |                     continue
 164 |                 answer = answers_by_pair.get((question.pk, submission.pk))
 165 |                 if not answer or not answer.is_answered:
 166 |                     missing.append(question)
 167 |                     break
 168 | 
 169 |     if speaker_questions:
 170 |         answers_by_question = {
 171 |             a.question_id: a
 172 |             for a in Answer.objects.filter(
 173 |                 question__in=speaker_questions, speaker=speaker
 174 |             )
 175 |             .select_related("question")
 176 |             .prefetch_related("options")
 177 |         }
 178 |         for question in speaker_questions:
 179 |             answer = answers_by_question.get(question.pk)
 180 |             if not answer or not answer.is_answered:
 181 |                 missing.append(question)
 182 |     return missing
