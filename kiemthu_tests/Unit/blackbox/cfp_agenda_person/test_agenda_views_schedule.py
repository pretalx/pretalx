import pytest
from django.http import HttpResponse

from pretalx.agenda.views.schedule import ScheduleMixin, ScheduleView
from pretalx.schedule.domain.release import freeze_schedule
from tests.factories import EventFactory
from tests.utils import make_request, make_view


@pytest.mark.django_db
def test_U225_BB_01():
    event = EventFactory()
    freeze_schedule(event.wip_schedule, name="v2")
    request = make_request(event)
    view = make_view(ScheduleMixin, request)
    schedule = view.get_object()
    assert schedule.version == "v2"
    assert schedule.event is event


@pytest.mark.django_db
def test_U225_BB_02():
    event = EventFactory()
    freeze_schedule(event.wip_schedule, name="v1")
    freeze_schedule(event.wip_schedule, name="v2")
    request = make_request(event)
    view = make_view(ScheduleMixin, request, version="V1")
    schedule = view.get_object()
    assert schedule.version == "v1"
    assert schedule.event is event


@pytest.mark.django_db
def test_U225_BB_03():
    event = EventFactory()
    request = make_request(event)
    view = make_view(ScheduleMixin, request, version="nope")
    assert view.get_object() is None


@pytest.mark.django_db
@pytest.mark.parametrize(
    "accept_header, expected",
    [
        (None, "text"),
        (" */* ", "text"),
        ("text/html,application/xhtml+xml", "html"),
        ("text/plain", "text"),
        ("application/xml", "frab_xml"),
        ("application/json", "frab_json"),
        ("image/png", "html"),
    ],
    ids=[
        "U102-BB-01",
        "U102-BB-02",
        "U102-BB-03",
        "U102-BB-04",
        "U102-BB-05",
        "U102-BB-06",
        "U102-BB-07",
    ],
)
def test_schedule_view_get_content_negotiation(mocker, accept_header, expected):
    event = EventFactory(is_public=True)
    freeze_schedule(event.wip_schedule, name="v1")
    headers = {"Accept": accept_header} if accept_header is not None else None
    request = make_request(event, headers=headers)
    view = make_view(ScheduleView, request)
    mocker.patch.object(
        ScheduleView,
        "get_text",
        return_value=HttpResponse("ascii", content_type="text/plain; charset=utf-8"),
    )
    mocker.patch(
        "django.views.generic.TemplateView.get",
        return_value=HttpResponse("html", content_type="text/html"),
    )
    response = view.get(request)
    if expected == "text":
        assert response["Content-Type"].startswith("text/plain")
        assert response.content == b"ascii"
    elif expected == "html":
        assert response.status_code == 200
        assert response.content == b"html"
    elif expected == "frab_xml":
        assert response.status_code == 303
        assert response["Location"] == event.urls.frab_xml.full()
    elif expected == "frab_json":
        assert response.status_code == 303
        assert response["Location"] == event.urls.frab_json.full()
