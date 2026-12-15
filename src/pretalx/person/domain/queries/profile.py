# SPDX-FileCopyrightText: 2026-present Tobias Kunze
# SPDX-License-Identifier: AGPL-3.0-only WITH LicenseRef-Pretalx-AGPL-3.0-Terms

from django.db.models import Count, Exists, OuterRef, Q, Subquery, Value
from django.db.models.functions import Coalesce

from pretalx.person.enums import SpeakerProfileOrigin
from pretalx.person.models import SpeakerProfile
from pretalx.schedule.models import TalkSlot
from pretalx.submission.domain.queries.submission import (
    annotate_slot_signup_status,
    talks_for_event,
)
from pretalx.submission.models.submission import SpeakerRole, SubmissionStates


def speaker_by_email(event, email):
    profiles = submitters_for_event(event, include_bare=True).filter(
        effective_email__iexact=email
    )
    profile = (
        profiles.annotate(
            has_submissions=Exists(SpeakerRole.objects.filter(speaker=OuterRef("pk")))
        )
        .order_by("-has_submissions", "pk")
        .first()
    )
    if profile:
        profile.event = event
    return profile


def other_speaker_profiles(speaker):
    return (
        SpeakerProfile.objects.with_scopes_disabled()
        .filter(user_id=speaker.user_id)
        .exclude(pk=speaker.pk)
    )


def visible_talk_slots(speaker, schedule=None):
    """Visible talk slots for ``speaker`` in ``schedule`` (or the event's
    current schedule).

    Returns an empty queryset when no schedule exists. Speakers within each
    slot are pre-sorted by their position.
    """
    schedule = schedule or speaker.event.current_schedule
    if not schedule:
        return TalkSlot.objects.none()
    queryset = (
        schedule.talks.filter(submission__speakers=speaker, is_visible=True)
        .select_related(
            "submission",
            "room",
            "submission__event",
            "submission__track",
            "submission__submission_type",
        )
        .prefetch_related("submission__tags")
        .with_sorted_speakers()
    )
    if schedule.event.get_feature_flag("attendee_signup"):
        queryset = annotate_slot_signup_status(queryset)
    return queryset


def speakers_for_event(event):
    """Speakers visible in ``event``'s current released schedule.

    Follows ``talks_for_event`` to prevent diverging between public
    sessions and public speakers.
    """
    return (
        # pk__in instead of Exists; cheaper in some cases
        SpeakerProfile.objects.filter(
            pk__in=SpeakerRole.objects.filter(
                submission__in=talks_for_event(event)
            ).values("speaker")
        )
        .select_related("event", "user", "profile_picture")
        .order_by("id")
    )


def submitters_for_event(event, include_bare=False):
    """Speakers who have any non-draft submission to ``event``.

    With include_bare, session-less speakers of non-CfP origin are
    included. CfP-origin speakers without any sessions are excluded
    as they are likely noise or have only drafts.
    """
    roles = SpeakerRole.objects.filter(speaker=OuterRef("pk"))
    submitter_filter = Q(Exists(roles.filter(submission__in=event.submissions.all())))
    if include_bare:
        submitter_filter |= Q(
            ~Exists(roles),
            origin__in=(SpeakerProfileOrigin.ORGA, SpeakerProfileOrigin.IMPORT),
        )
    return (
        SpeakerProfile.objects.filter(submitter_filter, event=event)
        .select_related("event", "user", "profile_picture")
        .order_by("id")
    )


def draft_only_speakers_for_event(event):
    """Speakers that only have draft submissions, for excluding them from querysets."""
    draft_submissions = event.submissions(manager="all_objects").filter(
        state=SubmissionStates.DRAFT
    )
    return SpeakerProfile.objects.filter(
        event=event, submissions__in=draft_submissions
    ).exclude(submissions__in=event.submissions.all())


REACHABLE_SPEAKER_FILTER = Q(user__isnull=False) | Q(email__gt="")


def filter_reachable(queryset):
    return queryset.filter(REACHABLE_SPEAKER_FILTER)


def annotate_speaker_submission_counts(qs, *, event, submissions):
    """Annotate a SpeakerProfile queryset with submission_count and
    accepted_submission_count for ``event``.

    Pass submissions the user may see, usually submissions_for_user.
    Need to be passed so that the counts are accurate and not e.g. limited
    by a pre-existing search on the queryset."""
    roles = SpeakerRole.objects.filter(
        speaker=OuterRef("pk"), submission__event=event, submission__in=submissions
    )

    def count(roles):
        return Coalesce(
            Subquery(
                roles.order_by()
                .values("speaker")
                .annotate(count=Count("pk"))
                .values("count")
            ),
            Value(0),
        )

    return qs.annotate(
        submission_count=count(roles),
        accepted_submission_count=count(
            roles.filter(submission__state__in=SubmissionStates.accepted_states)
        ),
    )


def annotate_user_submission_counts(qs, *, events):
    """Annotate a User queryset with submission_count and
    accepted_submission_count, scoped to ``events`` via the user's profiles."""
    events_filter = Q(profiles__submissions__event__in=events) & ~Q(
        profiles__submissions__state=SubmissionStates.DRAFT
    )
    return qs.annotate(
        submission_count=Count(
            "profiles__submissions", filter=events_filter, distinct=True
        ),
        accepted_submission_count=Count(
            "profiles__submissions",
            filter=events_filter
            & Q(profiles__submissions__state__in=SubmissionStates.accepted_states),
            distinct=True,
        ),
    )


def filter_by_accepted_role(qs, role):
    """Filter speakers/users on the ``accepted_submission_count`` annotation.
    The caller must have annotated ``accepted_submission_count`` first (see
    ``annotate_speaker_submission_counts`` / ``annotate_user_submission_counts``).
    """
    if role == "speaker":
        return qs.filter(accepted_submission_count__gt=0)
    if role == "submitter":
        return qs.filter(accepted_submission_count=0)
    return qs
