"""V2-324 (VerifyView.get_success_url) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user == user, session['verification_next']
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from urllib.parse import quote

import pytest
from django.contrib.auth.models import AnonymousUser
from django.test import RequestFactory
from django.urls import reverse

from pretalx.orga.views.auth import VerifyView


def _make_view(request_user, verification_next=None):
    request = RequestFactory().get("/orga/verify/")
    request.user = request_user
    request.session = {}
    if verification_next is not None:
        request.session["verification_next"] = verification_next
    view = VerifyView()
    view.request = request
    return view, request


@pytest.mark.parametrize(
    "nxt, expected",
    [("/orga/event/demo/", "/orga/event/demo/"), ("", None)],
    ids=["V2-324-BB-01", "V2-324-BB-02"],
)
def test_verify_success_url_same_user(nxt, expected):
    u = SimpleNamespace(pk=1)
    view, request = _make_view(request_user=u, verification_next=nxt)
    result = view.get_success_url(u)
    assert result == (expected or reverse("orga:event.list"))
    assert "verification_next" not in request.session


def test_V2_324_BB_03():
    u = SimpleNamespace(pk=1)
    view, request = _make_view(request_user=AnonymousUser(), verification_next="/x/")
    result = view.get_success_url(u)
    assert result == reverse("orga:login") + "?next=" + quote(reverse("orga:event.list"))
    assert request.session["verification_next"] == "/x/"
