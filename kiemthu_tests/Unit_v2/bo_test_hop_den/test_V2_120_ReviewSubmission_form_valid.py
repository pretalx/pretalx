"""V2-120 (ReviewSubmission.form_valid) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.qform.is_valid(), self.tags_form
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from django.contrib.messages.storage.fallback import FallbackStorage
from django.http import HttpResponse, HttpResponseRedirect
from django.test import RequestFactory
from pretalx.common.text.phrases import phrases
from pretalx.orga.views.review import ReviewSubmission


_rf = RequestFactory()

ERR = str(phrases.base.error_saving_changes)


def build_request(data=None, path="/"):
    request = _rf.post(path, data=data or {})
    request.session = {}
    request._messages = FallbackStorage(request)
    return request


def msgs(request):
    names = {10: "debug", 20: "info", 25: "success", 30: "warning", 40: "error"}
    return [(names[m.level], str(m.message)) for m in request._messages._queued_messages]


def _patch_super_method(monkeypatch, cls, method_name, replacement):
    for base in cls.__mro__[1:]:
        if method_name in base.__dict__:
            monkeypatch.setattr(base, method_name, replacement)
            return
    raise AssertionError(f"{method_name} not found in MRO of {cls.__name__}")


def _setup_view(monkeypatch, *, qform_valid, tags_valid=None):
    saved_reviews = []
    request = build_request()
    view = ReviewSubmission()
    view.request = request
    view.qform = MagicMock()
    view.qform.is_valid.return_value = qform_valid
    view.qform.review = None
    if tags_valid is None:
        view.tags_form = None
    else:
        view.tags_form = MagicMock()
        view.tags_form.is_valid.return_value = tags_valid

    def fake_super_form_valid(self, form):
        saved_reviews.append(form.instance)
        return HttpResponseRedirect("/orga/review/next/")

    def fake_super_form_invalid(self, form):
        return HttpResponse(status=200)

    _patch_super_method(monkeypatch, ReviewSubmission, "form_valid", fake_super_form_valid)
    _patch_super_method(monkeypatch, ReviewSubmission, "form_invalid", fake_super_form_invalid)
    form = SimpleNamespace(instance=SimpleNamespace(pk=1))
    return request, view, form, saved_reviews


def test_V2_120_BB_01(monkeypatch):
    request, view, form, saved_reviews = _setup_view(
        monkeypatch, qform_valid=True, tags_valid=None
    )
    resp = view.form_valid(form)
    assert len(saved_reviews) == 1
    assert view.qform.review is form.instance
    view.qform.save.assert_called_once_with()
    assert resp.status_code == 302
    assert msgs(request) == []


def test_V2_120_BB_02(monkeypatch):
    request, view, form, saved_reviews = _setup_view(
        monkeypatch, qform_valid=True, tags_valid=True
    )
    resp = view.form_valid(form)
    assert len(saved_reviews) == 1
    assert view.qform.review is form.instance
    view.qform.save.assert_called_once_with()
    view.tags_form.save.assert_called_once_with()
    assert resp.status_code == 302
    assert msgs(request) == []


def test_V2_120_BB_03(monkeypatch):
    request, view, form, saved_reviews = _setup_view(
        monkeypatch, qform_valid=False, tags_valid=None
    )
    resp = view.form_valid(form)
    assert msgs(request) == [("error", ERR)] and resp.status_code == 200
    assert saved_reviews == []
    view.qform.save.assert_not_called()


def test_V2_120_BB_04(monkeypatch):
    request, view, form, saved_reviews = _setup_view(
        monkeypatch, qform_valid=True, tags_valid=False
    )
    resp = view.form_valid(form)
    assert msgs(request) == [("error", ERR)] and resp.status_code == 200
    assert saved_reviews == []
    view.qform.save.assert_not_called()
    view.tags_form.save.assert_not_called()
