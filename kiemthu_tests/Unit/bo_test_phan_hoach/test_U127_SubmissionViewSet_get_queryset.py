# U127 (SubmissionViewSet.get_queryset) — Bộ test Phân hoạch
import pytest
from pretalx.api.views.submission import SubmissionViewSet
from tests.factories import (
    EventFactory,
    ScheduleFactory,
    SubmissionFactory,
    TalkSlotFactory,
)
from tests.utils import make_api_request, make_orga_user, make_view


@pytest.mark.django_db
def test_U127_BB_01():
    event = EventFactory()
    event.cfp.fields["availabilities"] = {"visibility": "optional"}
    event.cfp.save()
    event.feature_flags["attendee_signup"] = False
    event.save()
    sb = SubmissionFactory(event=event, code="BBB")
    sa = SubmissionFactory(event=event, code="AAA")
    user = make_orga_user(event=event)
    qs = make_view(SubmissionViewSet, make_api_request(event=event, user=user)).get_queryset()
    assert [s.code for s in qs] == ["AAA", "BBB"]
    lookups = [getattr(p, "prefetch_to", p) for p in qs._prefetch_related_lookups]
    assert {"reviews", "assigned_reviewers", "invitations"}.issubset(set(lookups))
    assert "speakers__answers" not in lookups
    assert not hasattr(sa, "_annotated_signup_status")
    assert sb in qs


@pytest.mark.django_db
def test_U127_BB_02():
    event = EventFactory()
    event.cfp.fields["availabilities"] = {"visibility": "optional"}
    event.cfp.save()
    event.feature_flags["attendee_signup"] = True
    event.save()
    v1 = ScheduleFactory(event=event, version="v1")
    sub = SubmissionFactory(event=event, state="confirmed")
    TalkSlotFactory(schedule=v1, submission=sub, is_visible=True)
    user = make_orga_user(event=event)
    qs = make_view(
        SubmissionViewSet,
        make_api_request(event=event, user=user, path="/?expand=speakers"),
    ).get_queryset()
    lookups = [getattr(p, "prefetch_to", p) for p in qs._prefetch_related_lookups]
    assert "speakers__answers" in lookups
    assert "speakers__availabilities" in lookups
    assert "reviews" in lookups
    assert hasattr(qs.first(), "_annotated_signup_status")


@pytest.mark.django_db
def test_U127_BB_03():
    event = EventFactory()
    event.feature_flags["show_schedule"] = True
    event.feature_flags["attendee_signup"] = False
    event.save()
    event.cfp.fields["availabilities"] = {"visibility": "do_not_ask"}
    event.cfp.save()
    v1 = ScheduleFactory(event=event, version="v1")
    sub_pub = SubmissionFactory(event=event, state="confirmed")
    TalkSlotFactory(schedule=v1, submission=sub_pub, is_visible=True)
    SubmissionFactory(event=event, state="submitted")
    qs = make_view(
        SubmissionViewSet,
        make_api_request(event=event, path="/?expand=speakers,answers.question"),
    ).get_queryset()
    assert list(qs) == [sub_pub]
    lookups = [getattr(p, "prefetch_to", p) for p in qs._prefetch_related_lookups]
    assert "speakers__answers" in lookups
    assert "speakers__availabilities" not in lookups
    assert "reviews" not in lookups
    assert "answers__options" in lookups


def test_U127_BB_04():
    view = make_view(SubmissionViewSet, make_api_request(event=None))
    assert view.get_queryset() is SubmissionViewSet.queryset
