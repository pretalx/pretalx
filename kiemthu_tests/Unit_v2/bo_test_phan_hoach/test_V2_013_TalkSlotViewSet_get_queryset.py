"""V2-013 (TalkSlotViewSet.get_queryset) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: self.event, self.is_orga, self.action, Input [self] → expand, query param filter (submission/schedule/schedule_version/speaker/room...), event.current_schedule (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U050 (TalkSlotViewSet.get_queryset) — Bộ test Phân hoạch
import pytest
from django.http import Http404
from rest_framework.exceptions import ValidationError
from pretalx.api.views.schedule import ScheduleViewSet, TalkSlotViewSet
from pretalx.schedule.domain.release import ScheduleReleaseError
from pretalx.schedule.models import Schedule
from tests.factories import (
    EventFactory,
    ScheduleFactory,
    SubmissionFactory,
    TalkSlotFactory,
)
from tests.utils import make_api_request, make_orga_user, make_view


def _release_view(event, user, data):
    req = make_api_request(event=event, user=user)
    req._full_data = data
    view = make_view(ScheduleViewSet, req)
    view.action = "release"
    view.format_kwarg = None
    return req, view


@pytest.mark.django_db
def test_U050_BB_01():
    event = EventFactory()
    v1 = ScheduleFactory(event=event, version="v1")
    s_v1 = TalkSlotFactory(schedule=v1, submission=SubmissionFactory(event=event, state="confirmed"))
    TalkSlotFactory(schedule=event.wip_schedule, submission=SubmissionFactory(event=event, state="confirmed"))
    user = make_orga_user(event=event)
    view = make_view(TalkSlotViewSet, make_api_request(event=event, user=user))
    view.action = "list"
    qs = view.get_queryset()
    assert list(qs) == [s_v1]


@pytest.mark.django_db
def test_U050_BB_02():
    event = EventFactory()
    event.feature_flags["show_schedule"] = True
    event.save()
    v1 = ScheduleFactory(event=event, version="v1")
    s_pub = TalkSlotFactory(
        schedule=v1,
        is_visible=True,
        submission=SubmissionFactory(event=event, state="confirmed"),
    )
    TalkSlotFactory(
        schedule=v1,
        is_visible=False,
        submission=SubmissionFactory(event=event, state="confirmed"),
    )
    view = make_view(
        TalkSlotViewSet,
        make_api_request(event=event, path="/?expand= submission"),
    )
    view.action = "list"
    qs = view.get_queryset()
    assert list(qs) == [s_pub]
    lookups = [getattr(p, "prefetch_to", p) for p in qs._prefetch_related_lookups]
    assert "submission__tags" in lookups
    assert "submission__resources" in lookups


@pytest.mark.django_db
def test_U050_BB_03():
    event = EventFactory()
    TalkSlotFactory(schedule=event.wip_schedule, submission=SubmissionFactory(event=event))
    user = make_orga_user(event=event)
    view = make_view(
        TalkSlotViewSet,
        make_api_request(event=event, user=user, path="/?expand=submissions"),
    )
    view.action = "list"
    qs = view.get_queryset()
    assert qs.count() == 0
    lookups = [getattr(p, "prefetch_to", p) for p in qs._prefetch_related_lookups]
    assert "submission__tags" not in lookups


@pytest.mark.django_db
def test_U050_BB_04():
    event = EventFactory()
    ScheduleFactory(event=event, version="v1")
    s_wip = TalkSlotFactory(schedule=event.wip_schedule, submission=SubmissionFactory(event=event))
    user = make_orga_user(event=event)
    view = make_view(
        TalkSlotViewSet,
        make_api_request(
            event=event,
            user=user,
            path=f"/?schedule={event.wip_schedule.pk}&expand=submission.track",
        ),
    )
    view.action = "list"
    qs = view.get_queryset()
    assert s_wip in qs
    lookups = [getattr(p, "prefetch_to", p) for p in qs._prefetch_related_lookups]
    assert "submission__track" in lookups


@pytest.mark.django_db
def test_U050_BB_05():
    event = EventFactory()
    v0 = ScheduleFactory(event=event, version="v0")
    ScheduleFactory(event=event, version="v1")
    s_v0 = TalkSlotFactory(schedule=v0, submission=SubmissionFactory(event=event))
    user = make_orga_user(event=event)
    view = make_view(
        TalkSlotViewSet,
        make_api_request(event=event, user=user, path="/?expand=submission.submission_type"),
    )
    view.action = "retrieve"
    qs = view.get_queryset()
    assert s_v0 in qs
    assert "submission_type" in qs.query.select_related["submission"]


def test_U050_BB_06():
    view = make_view(TalkSlotViewSet, make_api_request(event=None))
    assert view.get_queryset() is TalkSlotViewSet.queryset
