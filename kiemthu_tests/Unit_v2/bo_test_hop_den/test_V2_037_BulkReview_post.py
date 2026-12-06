"""V2-037 (BulkReview.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): POST['_submission'], header HX-Request, ReviewForm.is_valid(), Input [self, request] → form.has_changed(), review cũ của user cho submission
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.contrib.messages.storage.fallback import FallbackStorage
from django.db import transaction
from django.http import HttpResponse
from django.test import RequestFactory

from pretalx.common.text.phrases import phrases
from pretalx.orga.views.review import BulkReview

V = "pretalx.orga.views.review."
ERR = str(phrases.base.error_saving_changes)
_rf = RequestFactory()


@pytest.fixture(autouse=True)
def _noop_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: None)


def _build_request(event, user, data=None, headers=None, path="/bulk/"):
    kw = {f"HTTP_{k.upper().replace('-', '_')}": v for k, v in (headers or {}).items()}
    request = _rf.post(path, data=data or {}, **kw)
    request.event = event
    request.user = user
    request.session = {}
    request._messages = FallbackStorage(request)
    return request


def _msgs(request):
    names = {10: "debug", 20: "info", 25: "success", 30: "warning", 40: "error"}
    return [(names[m.level], str(m.message)) for m in request._messages._queued_messages]


def _make_bulk_view(
    *,
    submission_code="ABC",
    submission_exists=True,
    existing_review=None,
    form=None,
    data=None,
    headers=None,
):
    submission = SimpleNamespace(code=submission_code, pk=1) if submission_exists else None
    user = SimpleNamespace(pk=7)
    event = SimpleNamespace(
        reviews=SimpleNamespace(
            filter=lambda **kw: SimpleNamespace(
                prefetch_related=lambda *args: SimpleNamespace(first=lambda: existing_review)
            )
        )
    )
    request = _build_request(event, user, data=data, headers=headers)
    view = BulkReview()
    view.request = request
    view.categories = []
    view.can_view_speakers = True
    view.submissions = SimpleNamespace(
        filter=lambda **kw: SimpleNamespace(
            first=lambda: submission if kw.get("code") == submission_code else None
        )
    )
    if form is not None:
        view._build_form = MagicMock(return_value=form)
    return request, view, submission


def test_V2_037_BB_01():
    cat_id = 10
    score_id = "2"
    saved_reviews = []
    form = MagicMock()
    form.is_valid.return_value = True
    form.has_changed.return_value = True
    form.save.side_effect = lambda: saved_reviews.append({"score": 2})

    data = {"_submission": "ABC", f"ABC-score_{cat_id}": score_id, "ABC-text": "ok"}
    request, view, abc = _make_bulk_view(submission_code="ABC", form=form, data=data)

    resp = view.post(request)

    view._build_form.assert_called_once_with(abc, instance=None, bind_data=True)
    assert form.save.called and saved_reviews == [{"score": 2}]
    assert _msgs(request) == [("success", str(phrases.base.saved))]
    assert resp.status_code == 302 and resp.url == "/bulk/"


def test_V2_037_BB_02(mocker):
    cat_id = 10
    score_id = "1"
    existing_review = SimpleNamespace(pk=5, text="ok")
    form = MagicMock()
    form.is_valid.return_value = True
    form.has_changed.return_value = False

    render = mocker.patch(V + "render", return_value=HttpResponse())
    data = {"_submission": "ABC", f"ABC-score_{cat_id}": score_id, "ABC-text": "ok"}
    request, view, abc = _make_bulk_view(
        submission_code="ABC",
        existing_review=existing_review,
        form=form,
        data=data,
        headers={"HX-Request": "true"},
    )

    resp = view.post(request)

    view._build_form.assert_called_once_with(abc, instance=existing_review, bind_data=True)
    assert not form.save.called
    template, ctx = render.call_args.args[1], render.call_args.args[2]
    assert template == "orga/review/bulk.html#bulk-review-row"
    assert ctx["row"]["state"] == "saved" and ctx["row"]["submission"] == abc
    assert resp.status_code == 200


def test_V2_037_BB_03():
    request, view, _ = _make_bulk_view(submission_code="ABC", data={})
    resp = view.post(request)
    assert _msgs(request) == [("error", ERR)]
    assert resp.status_code == 302 and resp.url == "/bulk/"


def test_V2_037_BB_04():
    request, view, _ = _make_bulk_view(
        submission_code="ABC",
        data={"_submission": "NOPE"},
        headers={"HX-Request": "true"},
    )
    resp = view.post(request)
    assert resp.status_code == 404 and resp.content == b"" and _msgs(request) == []


def test_V2_037_BB_05():
    cat_id = 10
    form = MagicMock()
    form.is_valid.return_value = False
    form.errors = {f"score_{cat_id}": ["Invalid choice."]}

    data = {"_submission": "ABC", f"ABC-score_{cat_id}": "99"}
    request, view, _ = _make_bulk_view(submission_code="ABC", form=form, data=data)

    resp = view.post(request)

    assert not form.save.called
    assert _msgs(request) == [("error", ERR)]
    assert resp.status_code == 302 and resp.url == "/bulk/"


def test_V2_037_BB_06(mocker):
    cat_id = 10
    form = MagicMock()
    form.is_valid.return_value = False
    form.errors = {f"score_{cat_id}": ["Invalid choice."]}

    render = mocker.patch(V + "render", return_value=HttpResponse())
    data = {"_submission": "ABC", f"ABC-score_{cat_id}": "99"}
    request, view, _ = _make_bulk_view(
        submission_code="ABC",
        form=form,
        data=data,
        headers={"HX-Request": "true"},
    )

    resp = view.post(request)

    row = render.call_args.args[2]["row"]
    assert resp.status_code == 200
    assert render.call_args.args[1] == "orga/review/bulk.html#bulk-review-row"
    assert row["state"] == "error" and f"score_{cat_id}" in row["form"].errors
    assert not form.save.called
