# SPDX-FileCopyrightText: 2025-present Tobias Kunze
# SPDX-License-Identifier: AGPL-3.0-only WITH LicenseRef-Pretalx-AGPL-3.0-Terms

from django.db.models import Count, Exists, F, OuterRef, Q

from pretalx.orga.rules import can_view_speaker_names
from pretalx.person.domain.queries.profile import submitters_for_event
from pretalx.person.models import SpeakerProfile
from pretalx.person.rules import is_reviewer
from pretalx.submission.enums import QuestionTarget, QuestionVariant, SubmissionStates
from pretalx.submission.models import Answer, Question, Submission


def active_questions(
    event,
    *,
    target=QuestionTarget.SUBMISSION,
    track=None,
    submission_type=None,
    for_reviewers=False,
    skip_limited=False,
):
    """Active questions in a given answering scope.

    ``target=None`` includes every non-reviewer target.
    ``skip_limited=True`` drops any question restricted to specific tracks or
    submission types (and ignores ``track`` / ``submission_type``).
    """
    queryset = event.questions(manager="all_objects").filter(active=True)
    if target:
        queryset = queryset.filter(target=target)
    else:
        queryset = queryset.exclude(target=QuestionTarget.REVIEWER)
    if skip_limited:
        queryset = queryset.filter(tracks__isnull=True, submission_types__isnull=True)
    else:
        if track:
            queryset = queryset.filter(Q(tracks__in=[track]) | Q(tracks__isnull=True))
        if submission_type:
            queryset = queryset.filter(
                Q(submission_types__in=[submission_type])
                | Q(submission_types__isnull=True)
            )
    if for_reviewers:
        queryset = queryset.filter(is_visible_to_reviewers=True)
    return (
        queryset.select_related("event", "event__cfp")
        .prefetch_related("options")
        .order_by("-target", "position", "id")
    )


def questions_for_user(event, user):
    """Questions the user can see, with team-access filtering.

    A reviewer without submission edit perms is treated as a reviewer here
    regardless of any other perms (e.g. event settings) they may also hold,
    so they never see questions hidden from reviewers in review/listing views.
    """
    restricted_reviewer = (
        not user.is_anonymous
        and not user.has_perm("submission.orga_update_submission", event)
        and is_reviewer(user, event)
    )
    if restricted_reviewer and can_view_speaker_names(user, event):
        queryset = event.questions(manager="all_objects").filter(
            Q(is_visible_to_reviewers=True) | Q(target=QuestionTarget.REVIEWER),
            active=True,
        )
    elif restricted_reviewer:
        # Anonymised review phase: reviewers see only public questions
        queryset = event.questions.filter(is_public=True)
    elif user.has_perm("submission.update_question", event):
        # Organisers with edit permissions can see everything
        queryset = event.questions(manager="all_objects").all()
    elif user.has_perm("submission.orga_list_question", event):
        # Other team members can either view all active questions
        # or only questions open to reviewers
        queryset = event.questions(manager="all_objects").all()
    elif user.has_perm("submission.list_question", event):
        # Anonymous and low-perm users see public questions only
        queryset = event.questions.filter(is_public=True)
    else:
        return event.questions.none()

    return (
        queryset.filter(limit_teams_filter(user))
        .select_related("event", "event__cfp")
        .distinct()
    )


def limit_teams_filter(user):
    """A filter for questions the user may see depending on team filters."""
    if user.is_anonymous:
        return Q(limit_teams__isnull=True)
    return Q(limit_teams__isnull=True) | Q(limit_teams__in=user.teams.all())


def filter_submissions_by_speaker_role(qs, role):
    if role == "confirmed":
        return qs.filter(state=SubmissionStates.CONFIRMED)
    if role == "accepted":
        return qs.filter(state__in=list(SubmissionStates.accepted_states))
    return qs


def question_scope_submissions(event, *, role=None, track=None, submission_type=None):
    """The submissions covered by a question-statistics scope."""
    talks = filter_submissions_by_speaker_role(event.submissions.all(), role)
    if track:
        talks = talks.filter(track=track)
    if submission_type:
        talks = talks.filter(submission_type=submission_type)
    return talks


def question_scope_speakers(event, submissions=None):
    """The speakers covered by a question-statistics scope."""
    if submissions is None:
        return submitters_for_event(event, include_bare=True)
    return submitters_for_event(event).filter(submissions__in=submissions).distinct()


def question_applies_to_submission(question, submission):
    track_ids = {track.pk for track in question.tracks.all()}
    type_ids = {
        submission_type.pk for submission_type in question.submission_types.all()
    }
    return (
        not track_ids or not submission.track_id or submission.track_id in track_ids
    ) and (not type_ids or submission.submission_type_id in type_ids)


def question_applies_to_any_submission(question, submissions):
    if not (question.tracks.all() or question.submission_types.all()):
        return True
    return any(
        question_applies_to_submission(question, submission)
        for submission in submissions
    )


def missing_questions_for_speaker(*, speaker, submissions, questions):
    """Questions a speaker hasn't fully answered for submissions."""
    speaker_submissions = list(submissions.filter(speakers=speaker))
    submission_questions = [
        q for q in questions if q.target == QuestionTarget.SUBMISSION
    ]
    speaker_questions = [
        q
        for q in questions
        if q.target == QuestionTarget.SPEAKER
        and question_applies_to_any_submission(q, speaker_submissions)
    ]

    missing = []
    if submission_questions and speaker_submissions:
        answers_by_pair = {
            (a.question_id, a.submission_id): a
            for a in Answer.objects.filter(
                question__in=submission_questions, submission__in=speaker_submissions
            )
            .select_related("question")
            .prefetch_related("options")
        }
        for question in submission_questions:
            for submission in speaker_submissions:
                if not question_applies_to_submission(question, submission):
                    continue
                answer = answers_by_pair.get((question.pk, submission.pk))
                if not answer or not answer.is_answered:
                    missing.append(question)
                    break

    if speaker_questions:
        answers_by_question = {
            a.question_id: a
            for a in Answer.objects.filter(
                question__in=speaker_questions, speaker=speaker
            )
            .select_related("question")
            .prefetch_related("options")
        }
        for question in speaker_questions:
            answer = answers_by_question.get(question.pk)
            if not answer or not answer.is_answered:
                missing.append(question)
    return missing


def count_missing_answers(question, *, filter_speakers=None, filter_talks=None):
    """How many answers are missing for ``question``.

    Only meaningful for submission and speaker questions; reviewer questions
    return ``0``. Pass ``filter_speakers`` or ``filter_talks`` (querysets) to
    restrict the scope.
    """
    answers = question.answers.all()
    filter_talks = filter_talks or Submission.objects.none()
    filter_speakers = filter_speakers or SpeakerProfile.objects.none()
    if filter_speakers or filter_talks:
        answers = answers.filter(
            Q(speaker__in=filter_speakers) | Q(submission__in=filter_talks)
        )
    answer_count = answers.count()
    if question.target == QuestionTarget.SUBMISSION:
        submissions = filter_talks or question.event.submissions.all()
        return max(submissions.count() - answer_count, 0)
    if question.target == QuestionTarget.SPEAKER:
        speakers = filter_speakers or submitters_for_event(
            question.event, include_bare=True
        )
        return max(speakers.count() - answer_count, 0)
    return 0


def question_answer_summary(*, question, talks, speakers):
    """Counts and grouped answers for ``question`` over a filtered scope."""
    answers = (
        question.answers.filter(Q(speaker__in=speakers) | Q(submission__in=talks))
        .order_by("pk")
        .distinct()
    )
    match question.variant:
        case QuestionVariant.CHOICES | QuestionVariant.MULTIPLE:
            grouped_answers = (
                answers.order_by("options")
                .values("options", "options__answer")
                .annotate(count=Count("id"))
                .order_by("-count")
            )
        case QuestionVariant.FILE:
            grouped_answers = [{"answer": answer, "count": 1} for answer in answers]
        case _:
            grouped_answers = (
                answers.order_by("answer")
                .values("answer")
                .annotate(count=Count("id"))
                .order_by("-count")
            )
    return {
        "answer_count": answers.count(),
        "missing_answers": count_missing_answers(
            question, filter_speakers=speakers, filter_talks=talks
        ),
        "grouped_answers": grouped_answers,
    }


def annotate_answer_count(queryset, event):
    """Annotates with unfiltered answer counts, so the numbers are correct
    even if we are looking at a pre-filtered list."""
    return queryset.annotate(
        answer_count=Count(
            "answers",
            filter=Q(answers__submission__in=event.submissions.all())
            | Q(answers__speaker__in=question_scope_speakers(event)),
            distinct=True,
        )
    )


def answers_for_user(event, user):
    """Answers to questions the user can see, with options prefetched."""
    question_ids = list(questions_for_user(event, user).values_list("pk", flat=True))
    return Answer.objects.filter(question_id__in=question_ids).prefetch_related(
        "options"
    )


def public_speaker_answer_filter():
    return Q(
        question__is_public=True,
        question__active=True,
        question__event=F("speaker__event"),
        question__target=QuestionTarget.SPEAKER,
    )


def public_submission_answer_filter():
    types = Question.submission_types.through.objects.filter(
        question=OuterRef("question")
    )
    tracks = Question.tracks.through.objects.filter(question=OuterRef("question"))
    return (
        Q(
            question__is_public=True,
            question__active=True,
            question__event=F("submission__event"),
            question__target=QuestionTarget.SUBMISSION,
        )
        & (
            ~Exists(types)
            | Exists(
                types.filter(submissiontype=OuterRef("submission__submission_type"))
            )
        )
        & (
            Q(submission__track__isnull=True)
            | ~Exists(tracks)
            | Exists(tracks.filter(track=OuterRef("submission__track")))
        )
    )


def public_answers_for_speaker(speaker):
    """Public-facing speaker-target answers for speaker's profile page."""
    return (
        speaker.answers.filter(public_speaker_answer_filter())
        .select_related("question")
        .prefetch_related("options")
        .order_by("question__position")
    )


def public_answers_for_submission(submission):
    """Public-facing submission answers for the public talk page."""
    return (
        submission.answers.filter(public_submission_answer_filter())
        .select_related("question")
        .prefetch_related("options")
        .order_by("question__position")
    )
