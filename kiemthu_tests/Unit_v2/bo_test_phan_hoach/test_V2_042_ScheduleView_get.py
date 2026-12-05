"""V2-042 (ScheduleView.get) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: Accept header (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U102 (ScheduleView.get) — Bộ test Phân hoạch
import pytest
from django.http import HttpResponse
from pretalx.agenda.views.schedule import ScheduleMixin, ScheduleView
from pretalx.schedule.domain.release import freeze_schedule
from tests.factories import EventFactory
from tests.utils import make_request, make_view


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
