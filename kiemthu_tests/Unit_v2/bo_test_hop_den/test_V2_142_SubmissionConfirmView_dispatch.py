"""V2-142 (SubmissionConfirmView.dispatch) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user, quyền submission.is_speaker_submission
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from django.contrib.auth.models import AnonymousUser
from django.http import HttpResponse
from django.template.response import TemplateResponse
from django.test import RequestFactory

from pretalx.cfp.views import user as user_views
from pretalx.cfp.views.user import SubmissionConfirmView

RF = RequestFactory()


def _dispatch_confirm(submission, user):
    request = RF.get("/confirm/")
    request.event = submission.event
    request.user = user
    view = SubmissionConfirmView()
    view.request = request
    view.args = ()
    view.kwargs = {"event": submission.event.slug, "code": submission.code}
    view.__dict__["submission"] = submission
    return view.dispatch(request, event=submission.event.slug, code=submission.code)


def test_V2_142_BB_01(monkeypatch):
    sub = SimpleNamespace(code="SUB1", event=SimpleNamespace(slug="ev"))
    user = SimpleNamespace(
        is_anonymous=False,
        has_perm=MagicMock(return_value=True),
    )
    monkeypatch.setattr(
        user_views.LoggedInEventPageMixin,
        "dispatch",
        lambda self, req, *a, **kw: TemplateResponse(req, [SubmissionConfirmView.template_name]),
    )
    resp = _dispatch_confirm(sub, user)
    assert resp.status_code == 200
    assert resp.template_name == [SubmissionConfirmView.template_name]
    user.has_perm.assert_called_once_with("submission.is_speaker_submission", sub)


def test_V2_142_BB_02(monkeypatch):
    sub = SimpleNamespace(code="SUB1", event=SimpleNamespace(slug="ev"))
    sentinel = HttpResponse("login")
    login = MagicMock(return_value=sentinel)
    monkeypatch.setattr(user_views, "get_login_redirect", login)
    assert _dispatch_confirm(sub, AnonymousUser()) is sentinel
    login.assert_called_once()


def test_V2_142_BB_03(monkeypatch):
    sub = SimpleNamespace(code="SUB1", event=SimpleNamespace(slug="ev"))
    user = SimpleNamespace(
        is_anonymous=False,
        has_perm=MagicMock(return_value=False),
    )
    render = MagicMock(return_value=HttpResponse())
    monkeypatch.setattr(user_views, "render", render)
    resp = _dispatch_confirm(sub, user)
    assert resp.status_code == 200
    assert render.call_args.args[1] == "cfp/event/user_submission_confirm_error.html"
