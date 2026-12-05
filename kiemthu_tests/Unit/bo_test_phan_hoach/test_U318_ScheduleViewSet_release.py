# U318 (ScheduleViewSet.release) — Bộ test Phân hoạch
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
@pytest.mark.parametrize(
    "payload, expected_version, expected_comment",
    [
        ({"version": "v1", "comment": "first"}, "v1", "first"),
        ({"version": "v2"}, "v2", None),
    ],
    ids=["U318-BB-01", "U318-BB-02"],
)
def test_schedule_release_ok(payload, expected_version, expected_comment, mocker):
    event = EventFactory()
    user = make_orga_user(event=event)
    mock_freeze = mocker.patch(
        "pretalx.api.views.schedule.freeze_schedule",
        side_effect=lambda wip, **kw: (ScheduleFactory(event=event, version=kw["name"]), wip),
    )
    req, view = _release_view(event, user, payload)
    resp = view.release(req, event=event.slug)
    assert resp.status_code == 201
    assert resp.data["version"] == expected_version
    mock_freeze.assert_called_once_with(
        event.wip_schedule,
        name=expected_version,
        user=user,
        notify_speakers=False,
        comment=expected_comment,
    )


@pytest.mark.django_db
def test_U318_BB_03(mocker):
    event = EventFactory()
    user = make_orga_user(event=event)
    mock_freeze = mocker.patch("pretalx.api.views.schedule.freeze_schedule")
    req, view = _release_view(event, user, {})
    with pytest.raises(ValidationError) as exc:
        view.release(req, event=event.slug)
    assert "version" in exc.value.detail
    mock_freeze.assert_not_called()


@pytest.mark.django_db
def test_U318_BB_04():
    event = EventFactory()
    ScheduleFactory(event=event, version="v1")
    user = make_orga_user(event=event)
    req, view = _release_view(event, user, {"version": "V1"})
    with pytest.raises(ValidationError) as exc:
        view.release(req, event=event.slug)
    assert "version" in exc.value.detail


@pytest.mark.django_db
def test_U318_BB_05():
    event = EventFactory()
    user = make_orga_user(event=event)
    req, view = _release_view(event, user, {"version": "a/b"})
    with pytest.raises(
        ValidationError,
        match="Schedule versions cannot contain slashes or be “.” or “..”.",
    ):
        view.release(req, event=event.slug)


@pytest.mark.django_db
def test_U318_BB_06(mocker):
    event = EventFactory()
    user = make_orga_user(event=event)
    mocker.patch(
        "pretalx.api.views.schedule.freeze_schedule",
        side_effect=ScheduleReleaseError("race"),
    )
    req, view = _release_view(event, user, {"version": "v3"})
    with pytest.raises(ValidationError) as exc:
        view.release(req, event=event.slug)
    assert "This schedule version was already released." in str(exc.value.detail["version"])
