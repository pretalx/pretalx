# U086 (ReviewViewSet.get_queryset) — Bộ test Phân hoạch
import pytest
from pretalx.api.views.review import ReviewViewSet
from tests.factories import EventFactory, ReviewFactory, SubmissionFactory
from tests.utils import make_api_request, make_orga_user, make_view


@pytest.mark.django_db
def test_U086_BB_01():
    event = EventFactory()
    other = EventFactory()
    r1 = ReviewFactory(submission=SubmissionFactory(event=event))
    r2 = ReviewFactory(submission=SubmissionFactory(event=event))
    ReviewFactory(submission=SubmissionFactory(event=other))
    user = make_orga_user(event=event)
    qs = make_view(ReviewViewSet, make_api_request(event=event, user=user)).get_queryset()
    assert list(qs) == [r1, r2]
    assert hasattr(qs.first(), "score")


@pytest.mark.django_db
def test_U086_BB_02(mocker):
    event = EventFactory()
    sx = SubmissionFactory(event=event)
    sy = SubmissionFactory(event=event)
    ReviewFactory(submission=sx)
    ry = ReviewFactory(submission=sy)
    user = make_orga_user(event=event)
    mocker.patch(
        "pretalx.api.views.review.submissions_for_user",
        return_value=event.submissions.filter(pk=sy.pk),
    )
    qs = make_view(
        ReviewViewSet,
        make_api_request(event=event, user=user, path="/?expand= submission"),
    ).get_queryset()
    assert list(qs) == [ry]
    assert "submission_type" in qs.query.select_related["submission"]
    assert "track" in qs.query.select_related["submission"]
    assert "submission__resources" in qs._prefetch_related_lookups


@pytest.mark.django_db
@pytest.mark.parametrize(
    "expand, prefetch_key, select_key",
    [
        ("scores.category", "scores__category__limit_tracks", None),
        ("submission.speakers", "submission__speakers__user", None),
        ("submission.track,user", None, ("submission", "user")),
        ("submission.tags,submission.assigned_reviewers", "submission__tags", None),
    ],
    ids=["U086-BB-03", "U086-BB-04", "U086-BB-05", "U086-BB-06"],
)
def test_review_viewset_expand(expand, prefetch_key, select_key):
    event = EventFactory()
    ReviewFactory(submission=SubmissionFactory(event=event))
    user = make_orga_user(event=event)
    qs = make_view(
        ReviewViewSet,
        make_api_request(event=event, user=user, path=f"/?expand={expand}"),
    ).get_queryset()
    if prefetch_key:
        lookups = [
            getattr(p, "prefetch_to", p) for p in qs._prefetch_related_lookups
        ]
        assert prefetch_key in lookups
    if select_key:
        assert "track" in qs.query.select_related[select_key[0]]
        assert select_key[1] in qs.query.select_related


def test_U086_BB_07():
    view = make_view(ReviewViewSet, make_api_request(event=None))
    assert view.get_queryset().count() == 0


@pytest.mark.django_db
def test_U086_BB_08():
    event = EventFactory()
    ReviewFactory(submission=SubmissionFactory(event=event))
    view = make_view(ReviewViewSet, make_api_request(event=event))
    assert view.get_queryset().count() == 0
