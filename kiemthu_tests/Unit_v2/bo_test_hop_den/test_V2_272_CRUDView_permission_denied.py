"""V2-272 (CRUDView.permission_denied) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.event, self.request.user.is_anonymous, self.request.resolver_match.namespaces
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.http import Http404, HttpResponseRedirect

from pretalx.common.views import generic as generic_module

from pretalx.common.views.generic import CRUDView

def test_V2_272_BB_01_cfp_anonymous_with_event_redirects(monkeypatch):
    redirect_resp = HttpResponseRedirect("/login/")
    seen = []

    def stub_login_redirect(req):
        seen.append(req)
        return redirect_resp

    monkeypatch.setattr(generic_module, "get_login_redirect", stub_login_redirect)
    request = SimpleNamespace(
        event=SimpleNamespace(slug="demo"),
        user=SimpleNamespace(is_anonymous=True),
        resolver_match=SimpleNamespace(namespaces=["cfp"]),
    )
    view = SimpleNamespace(request=request)

    assert CRUDView.permission_denied(view) is redirect_resp
    assert seen == [request]

@pytest.mark.parametrize(
    ("event", "is_anonymous", "namespaces"),
    [
        (None, True, ["cfp"]),
        (SimpleNamespace(slug="demo"), False, ["cfp"]),
        (SimpleNamespace(slug="demo"), True, ["orga"]),
    ],
    ids=["V2-272-BB-02", "V2-272-BB-03", "V2-272-BB-04"],
)
def test_permission_denied_raises_404(event, is_anonymous, namespaces):
    request = SimpleNamespace(
        event=event,
        user=SimpleNamespace(is_anonymous=is_anonymous),
        resolver_match=SimpleNamespace(namespaces=namespaces),
    )
    view = SimpleNamespace(request=request)

    with pytest.raises(Http404):
        CRUDView.permission_denied(view)
