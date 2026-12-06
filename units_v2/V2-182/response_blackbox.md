# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-182` (`ReviewSubmission.post`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_182_ReviewSubmission_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số bài bỏ qua trong phiên (session['<slug>_ignored_reviews']) | Số lượng phần tử (bước nhảy 1) | 2 bài | 0 (không thể < 0), 1 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Hành động gửi biểu mẫu (POST['review_submit']), Đánh giá hiện có của người dùng (Review), Số bài chưa đánh giá còn lại.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Hành động gửi biểu mẫu (POST['review_submit']) | A1: 'abstain'; A2: 'skip_for_now'; A3: 'save', rỗng hoặc thiếu (mặc định lưu); A4: 'save_and_next' hoặc giá trị khác | — |
| Đánh giá hiện có của người dùng (Review) | R1: Chưa có đánh giá; R2: Đã có đánh giá | — |
| Số bài bỏ qua trong phiên (session['<slug>_ignored_reviews']) | I1: Chưa có hoặc rỗng (0 bài); I2: Có từ 1 bài trở lên | I3: Đã chứa sẵn mã bài hiện tại (gây trùng lặp khi bỏ qua lại) |
| Số bài chưa đánh giá còn lại | N1: Từ 1 bài trở lên ngoài bài hiện tại; N0: 0 bài còn lại | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-182-BB-01` | Phân hoạch | review_submit: A1; review hiện có: R1; ignored_reviews: I1; số còn lại: N1 | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review; session không có conf_ignored_reviews | POST review_submit=abstain trên ABC | Tạo Review(user=U, submission=ABC) không score; 302 redirect tới get_success_url (trang review DEF) | Đúng như kết quả mong đợi | **Pass** |
| `V2-182-BB-02` | Phân hoạch | review_submit: A1; review hiện có: R2; ignored_reviews: I2; số còn lại: N0 | event slug 'conf'; reviewer U; chỉ có submission ABC (pk=10); U đã có review ABC; session['conf_ignored_reviews']=[10] | POST review_submit=abstain trên ABC | Không tạo review mới (get_or_create, số review U-ABC vẫn 1); không còn submission chưa review → ignore list reset về []; message success 'You have no proposals left to review!'; 302 tới event.orga_urls.reviews | Đúng như kết quả mong đợi | **Pass** |
| `V2-182-BB-03` | Phân hoạch | review_submit: A3 ('save'); review hiện có: R2 | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review; U đã có review ABC score 1 | POST review_submit=save, score=3 trên ABC | Review cũ được cập nhật score 3 (không tạo review mới); 302 tới ABC.orga_urls.reviews | Đúng như kết quả mong đợi | **Pass** |
| `V2-182-BB-04` | Phân hoạch | review_submit: A3 (thiếu); review hiện có: R1; số còn lại: N1 | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review | POST score hợp lệ, không có review_submit | Đi vào super().post (CreateOrUpdateView): Review được validate và lưu; vì review_submit=None ≠ 'save' nên get_success_url chọn submission chưa review kế tiếp → 302 tới DEF.orga_urls.reviews | Đúng như kết quả mong đợi | **Pass** |
| `V2-182-BB-05` | Phân hoạch | review_submit: A4; review hiện có: R1; số còn lại: N1 | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review | POST review_submit=save_and_next, score hợp lệ trên ABC | Đi vào super().post: Review(user=U, submission=ABC) được lưu; get_success_url chọn submission chưa review kế tiếp → 302 tới DEF.orga_urls.reviews | Đúng như kết quả mong đợi | **Pass** |
| `V2-182-BB-06` | Phân hoạch | review_submit: A2; ignored_reviews: I3 (pk trùng) | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review; session['conf_ignored_reviews']=[10] | POST skip_for_now lại trên ABC | Mong đợi list không trùng ([10]); thực tế thành [10, 10] [NGHI LỖI: không loại trùng pk trong ignore list] | Fail (NGHI LỖI: không loại trùng pk trong ignore list) | **Fail** |
| `V2-182-BB-07` | Biên | review_submit: A2; ignored_reviews: I1 / 0 phần tử (min) | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review | POST review_submit=skip_for_now trên ABC, session trống | session['conf_ignored_reviews']=[10]; 302 tới DEF.orga_urls.reviews | Đúng như kết quả mong đợi | **Pass** |
| `V2-182-BB-08` | Cận biên | review_submit: A2; ignored_reviews: I2 / 1 phần tử (min+1) | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review; session['conf_ignored_reviews']=[11]; thêm GHI (pk=12) chưa review | POST skip_for_now trên ABC | Danh sách gồm [11, 10]; 302 tới GHI.orga_urls.reviews | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_182_ReviewSubmission_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_182_ReviewSubmission_post.py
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
```
