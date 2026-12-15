# SPDX-FileCopyrightText: 2018-present Tobias Kunze
# SPDX-License-Identifier: AGPL-3.0-only WITH LicenseRef-Pretalx-AGPL-3.0-Terms

from django.db.models import Prefetch
from django.utils.functional import cached_property
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, viewsets
from rest_framework.permissions import SAFE_METHODS

from pretalx.api.documentation import (
    build_expand_docs,
    build_search_docs,
    extend_schema,
    extend_schema_view,
)
from pretalx.api.filters.ordering import TiebreakerOrderingFilter
from pretalx.api.filters.review import ReviewFilter
from pretalx.api.serializers.review import ReviewSerializer, ReviewWriteSerializer
from pretalx.api.views.mixins import ActivityLogMixin, PretalxViewSetMixin
from pretalx.submission.domain.queries.question import limit_teams_filter
from pretalx.submission.domain.queries.submission import submissions_for_user
from pretalx.submission.domain.review import delete_review
from pretalx.submission.enums import SubmissionContext
from pretalx.submission.models import Answer, Review, Submission


class ReviewSearchFilter(filters.SearchFilter):
    def get_search_fields(self, view, request):
        if view.can_see_reviewer_names:
            return ("submission__title", "user__name")
        return ("submission__title",)


@extend_schema_view(
    list=extend_schema(
        summary="List Reviews",
        parameters=[
            build_search_docs("submission.title", "user.name"),
            build_expand_docs(
                "user",
                "scores.category",
                "submission",
                "submission.speakers",
                "submission.track",
                "submission.submission_type",
                "submission.tags",
            ),
        ],
    ),
    retrieve=extend_schema(
        summary="Show Review",
        parameters=[build_expand_docs("user", "submission", "scores.category")],
    ),
    create=extend_schema(
        summary="Create Review",
        request=ReviewWriteSerializer,
        responses={201: ReviewSerializer},
    ),
    update=extend_schema(
        summary="Update Reviews",
        request=ReviewWriteSerializer,
        responses={200: ReviewSerializer},
    ),
    partial_update=extend_schema(
        summary="Update Reviews (Partial Update)",
        request=ReviewWriteSerializer,
        responses={200: ReviewSerializer},
    ),
    destroy=extend_schema(summary="Delete Reviews"),
)
class ReviewViewSet(ActivityLogMixin, PretalxViewSetMixin, viewsets.ModelViewSet):
    serializer_class = ReviewSerializer
    queryset = Review.objects.none()
    filter_backends = (
        ReviewSearchFilter,
        TiebreakerOrderingFilter,
        DjangoFilterBackend,
    )
    filterset_class = ReviewFilter
    ordering_fields = ("id", "created")
    ordering = ("id",)
    endpoint = "reviews"
    # We only permit access to this endpoint if the user can see all reviews,
    # as otherwise we would potentially have to filter for reviews to submissions
    # that the user has reviewed already.
    permission_map = {"list": "submission.list_all_review"}

    @cached_property
    def can_see_reviewer_names(self):
        return bool(
            self.event
            and self.request.user.has_perm(
                "submission.list_reviewers_review", self.event
            )
        )

    def get_unversioned_serializer_class(self):
        if self.request.method not in SAFE_METHODS:
            return ReviewWriteSerializer
        return ReviewSerializer

    @cached_property
    def visible_submissions(self):
        if not self.event:
            return Submission.objects.none()
        return submissions_for_user(
            self.event, self.request.user, context=SubmissionContext.REVIEW
        )

    def get_queryset(self):
        if not self.event or self.request.user.is_anonymous:
            # This happens only during API doc generation
            return Review.objects.none()

        queryset = (
            Review.objects.filter(
                submission__event=self.request.event,
                submission__in=self.visible_submissions,
            )
            .select_related("submission", "submission__event", "user")
            .with_scores()
            .prefetch_related(
                Prefetch(
                    "answers",
                    queryset=Answer.objects.filter(
                        question__in=self.request.event.questions(
                            manager="all_objects"
                        ).filter(limit_teams_filter(self.request.user))
                    )
                    .select_related("submission", "speaker")
                    .prefetch_related("options"),
                )
            )
            .order_by("pk")
        )
        expand = self.request.query_params.get("expand", "")
        if any(field.strip().startswith("submission") for field in expand.split(",")):
            queryset = queryset.select_related(
                "submission__submission_type", "submission__track"
            ).prefetch_related("submission__resources")
        if self.check_expanded_fields("scores.category"):
            queryset = queryset.prefetch_related("scores__category__limit_tracks")
        if self.check_expanded_fields("submission.speakers"):
            queryset = queryset.prefetch_related(
                Prefetch(
                    "submission__speakers__submissions",
                    queryset=self.visible_submissions,
                )
            )
        if fields := self.check_expanded_fields(
            "submission.track", "submission.submission_type", "user"
        ):
            queryset = queryset.select_related(
                *[field.replace(".", "__") for field in fields]
            )
        if fields := self.check_expanded_fields(
            "submission.tags", "submission.assigned_reviewers", "submission.speakers"
        ):
            expanded_paths = {"submission.speakers": "submission__speakers__user"}
            queryset = queryset.prefetch_related(
                *[
                    expanded_paths.get(field, field.replace(".", "__"))
                    for field in fields
                ]
            )
        return queryset

    def perform_destroy(self, instance):
        delete_review(instance, person=self.request.user)

    def get_serializer_context(self):
        result = super().get_serializer_context()
        result["submissions"] = self.visible_submissions
        # Only organisers and reviewers can reach this endpoint at all.
        result["public_tags"] = False
        result["public_resources"] = False
        return result
