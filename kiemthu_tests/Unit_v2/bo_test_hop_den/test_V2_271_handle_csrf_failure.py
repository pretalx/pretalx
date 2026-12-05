"""V2-271 (handle_csrf_failure) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request, reason
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import json

from django.http import HttpResponse

from django.test import RequestFactory

from pretalx.common.views import errors as errors_module

from pretalx.common.views.errors import handle_csrf_failure

def test_V2_271_BB_01_api_request_with_reason():
    request = RequestFactory().get("/api/events/")
    response = handle_csrf_failure(request, reason="Bad token")
    assert response.status_code == 403
    assert json.loads(response.content) == {"detail": "CSRF Failed: Bad token"}
    assert response["Access-Control-Allow-Origin"] == "*"

def test_V2_271_BB_02_api_request_default_reason():
    request = RequestFactory().post("/api/submissions/")
    response = handle_csrf_failure(request)
    assert response.status_code == 403
    assert json.loads(response.content) == {"detail": "CSRF Failed: "}

def test_V2_271_BB_03_web_request_with_reason(monkeypatch):
    request = RequestFactory().post("/orga/event/")
    expected = HttpResponse("csrf html", status=403)
    seen = {}

    def fake_csrf_failure(req, reason):
        seen["req"] = req
        seen["reason"] = reason
        return expected

    def fake_render(req, render_fn):
        seen["render_req"] = req
        return render_fn()

    monkeypatch.setattr(errors_module.csrf, "csrf_failure", fake_csrf_failure)
    monkeypatch.setattr(errors_module, "_render_in_event_context", fake_render)

    response = handle_csrf_failure(request, reason="Missing token")
    assert response is expected
    assert seen == {
        "render_req": request,
        "req": request,
        "reason": "Missing token",
    }

def test_V2_271_BB_04_web_request_default_reason(monkeypatch):
    request = RequestFactory().post("/cfp/")
    expected = HttpResponse("csrf default", status=403)
    seen = {}

    monkeypatch.setattr(
        errors_module.csrf,
        "csrf_failure",
        lambda req, reason: (seen.update(req=req, reason=reason) or expected),
    )
    monkeypatch.setattr(
        errors_module,
        "_render_in_event_context",
        lambda req, render_fn: render_fn(),
    )

    response = handle_csrf_failure(request)
    assert response is expected
    assert seen == {"req": request, "reason": ""}
