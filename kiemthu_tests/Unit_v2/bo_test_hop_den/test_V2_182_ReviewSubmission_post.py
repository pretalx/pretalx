"""V2-182 (ReviewSubmission.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): session['<slug>_ignored_reviews']
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): POST['review_submit'], review hiện có của user cho submission, số submission chưa review còn lại
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.contrib.messages.storage.fallback import FallbackStorage
from django.test import RequestFactory

from pretalx.orga.views import review as review_views
from pretalx.orga.views.review import ReviewSubmission


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

_rf = RequestFactory()


class _Session(dict):
    session_key = "sk"

    def cycle_key(self):
        pass

    def flush(self):
        self.clear()


class _FakeUnreviewedQS:
    def __init__(self, items):
        self._items = list(items)

    def exclude(self, *, pk__in):
        excluded = set(pk__in)
        return _FakeUnreviewedQS([s for s in self._items if s.pk not in excluded])

    def first(self):
        return self._items[0] if self._items else None


def _patch_super_method(monkeypatch, cls, method_name, replacement):
    for base in cls.__mro__[1:]:
        if method_name in base.__dict__:
            monkeypatch.setattr(base, method_name, replacement)
            return
    raise AssertionError(f"{method_name} not found in MRO of {cls.__name__}")


def _make_sub(pk, code):
    return SimpleNamespace(
        pk=pk,
        code=code,
        orga_urls=SimpleNamespace(reviews=f"/orga/conf/submissions/{code}/reviews/"),
    )


def _key(event):
    return f"{event.slug}_ignored_reviews"


def msgs(request):
    names = {10: "debug", 20: "info", 25: "success", 30: "warning", 40: "error"}
    return [(names[m.level], str(m.message)) for m in request._messages._queued_messages]


@pytest.fixture
def env(monkeypatch):
    event = SimpleNamespace(
        slug="conf",
        orga_urls=SimpleNamespace(reviews="/orga/conf/reviews/"),
    )
    rv = SimpleNamespace(pk=1)
    abc = _make_sub(10, "ABC")
    def_ = _make_sub(11, "DEF")
    ghi = _make_sub(12, "GHI")
    submissions = [abc, def_]
    reviews = []

    def fake_get_or_create(*, user, submission):
        for r in reviews:
            if r.user is user and r.submission is submission:
                return r, False
        r = SimpleNamespace(pk=len(reviews) + 1, user=user, submission=submission, score=None, scores=[])
        reviews.append(r)
        return r, True

    def fake_unreviewed(ev, user):
        reviewed_pks = {r.submission.pk for r in reviews if r.user is user}
        return _FakeUnreviewedQS([s for s in submissions if s.pk not in reviewed_pks])

    def fake_super_post(self, request, *args, **kwargs):
        r, _ = fake_get_or_create(user=self.request.user, submission=self.submission)
        score_val = self.request.POST.get("score")
        if score_val is not None:
            r.scores = [int(score_val)]
        return review_views.redirect(self.get_success_url())

    monkeypatch.setattr(review_views.Review.objects, "get_or_create", fake_get_or_create)
    monkeypatch.setattr(review_views, "unreviewed_submissions_for_user", fake_unreviewed)
    _patch_super_method(monkeypatch, ReviewSubmission, "post", fake_super_post)

    def post(sub, data, session=None):
        request = _rf.post(f"/orga/conf/submissions/{sub.code}/reviews/", data=data)
        request.event = event
        request.user = rv
        request.session = _Session(session or {})
        request._messages = FallbackStorage(request)
        view = ReviewSubmission()
        view.request = request
        view.args = ()
        view.kwargs = {"code": sub.code}
        view.submission = sub
        return request, view.post(request)

    return SimpleNamespace(
        event=event,
        rv=rv,
        abc=abc,
        def_=def_,
        ghi=ghi,
        submissions=submissions,
        reviews=reviews,
        post=post,
    )


def test_V2_182_BB_01(env):
    _, resp = env.post(env.abc, {"review_submit": "abstain"})
    assert len(env.reviews) == 1
    review = env.reviews[0]
    assert review.user is env.rv and review.submission is env.abc
    assert review.score is None and resp.status_code == 302 and resp.url == env.def_.orga_urls.reviews


def test_V2_182_BB_02(env):
    env.submissions[:] = [env.abc]
    env.reviews.append(SimpleNamespace(pk=1, user=env.rv, submission=env.abc, score=None, scores=[]))
    request, resp = env.post(env.abc, {"review_submit": "abstain"}, {_key(env.event): [env.abc.pk]})
    assert sum(1 for r in env.reviews if r.user is env.rv and r.submission is env.abc) == 1
    assert request.session[_key(env.event)] == []
    assert msgs(request) == [("success", "You have no proposals left to review!")]
    assert resp.status_code == 302 and resp.url == env.event.orga_urls.reviews


def test_V2_182_BB_03(env):
    review = SimpleNamespace(pk=1, user=env.rv, submission=env.abc, score=None, scores=[1])
    env.reviews.append(review)
    _, resp = env.post(env.abc, {"score": "2", "text": "t", "review_submit": "save"})
    assert sum(1 for r in env.reviews if r.user is env.rv and r.submission is env.abc) == 1
    assert review.scores == [2]
    assert resp.status_code == 302 and resp.url == env.abc.orga_urls.reviews


@pytest.mark.parametrize("extra", [{}, {"review_submit": "save_and_next"}], ids=["V2-182-BB-04", "V2-182-BB-05"])
def test_review_save_next(env, extra):
    _, resp = env.post(env.abc, {"score": "2", "text": "t", **extra})
    assert any(r.user is env.rv and r.submission is env.abc for r in env.reviews)
    assert resp.status_code == 302 and resp.url == env.def_.orga_urls.reviews


# NGHI LỖI: không loại trùng pk trong ignore list
def test_V2_182_BB_06(env):
    request, _ = env.post(env.abc, {"review_submit": "skip_for_now"}, {_key(env.event): [env.abc.pk]})
    assert request.session[_key(env.event)] == [env.abc.pk]


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


def test_V2_182_BB_07(env):
    request, resp = env.post(env.abc, {"review_submit": "skip_for_now"})
    assert request.session[_key(env.event)] == [env.abc.pk]
    assert resp.status_code == 302 and resp.url == env.def_.orga_urls.reviews


def test_V2_182_BB_08(env):
    env.submissions.append(env.ghi)
    request, resp = env.post(env.abc, {"review_submit": "skip_for_now"}, {_key(env.event): [env.def_.pk]})
    assert request.session[_key(env.event)] == [env.def_.pk, env.abc.pk]
    assert resp.status_code == 302 and resp.url == env.ghi.orga_urls.reviews
