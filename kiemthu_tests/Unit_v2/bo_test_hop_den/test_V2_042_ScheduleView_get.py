"""V2-042 (ScheduleView.get) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Accept header
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest
from django.http import HttpResponse
from django.test import RequestFactory

from pretalx.agenda.views.schedule import ScheduleView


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
        "V2-042-BB-01",
        "V2-042-BB-02",
        "V2-042-BB-03",
        "V2-042-BB-04",
        "V2-042-BB-05",
        "V2-042-BB-06",
        "V2-042-BB-07",
    ],
)
def test_schedule_view_get_content_negotiation(mocker, accept_header, expected):
    urls = SimpleNamespace(
        frab_xml=SimpleNamespace(full=lambda: "https://example.com/schedule.xml"),
        frab_json=SimpleNamespace(full=lambda: "https://example.com/schedule.json"),
    )
    event = SimpleNamespace(urls=urls)
    headers = {"HTTP_ACCEPT": accept_header} if accept_header is not None else {}
    request = RequestFactory().get("/schedule/", **headers)
    request.event = event

    view = ScheduleView()
    view.request = request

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
