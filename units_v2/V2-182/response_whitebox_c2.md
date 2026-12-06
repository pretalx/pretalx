# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-182` (`ReviewSubmission.post`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/review.py` (dòng 693–706)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_182_ReviewSubmission_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-182-WB-01 | `START → 1 → 2 → EXIT` | L695→L696 (Đúng) |
| P2 | V2-182-WB-02 | `START → 1 → 3 → 4 → EXIT` | L695→L700 (Sai); L700→L701 (Đúng) |
| P3 | V2-182-WB-03 | `START → 1 → 3 → 5 → EXIT` | L695→L700 (Sai); L700→L706 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-182-WB-01 | P1 | `test_review_submission_post_abstain` | rf = RequestFactory(); request = rf.post('/orga/review/S1/', {'review_submit': 'abstain'}); request.user = SimpleNamespace(pk=1) (+6 thiết lập) | assert calls == [{'user': request.user, 'submission': view.submission}]; assert response.status_code == 302; assert response.url == '/orga/review/next/' | L695→L696 (Đúng) | Pass |
| V2-182-WB-02 | P2 | `test_review_submission_post_skip_for_now` | rf = RequestFactory(); request = rf.post('/orga/review/S1/', {'review_submit': 'skip_for_now'}); request.event = SimpleNamespace(slug='conf') (+6 thiết lập) | assert request.session['conf_ignored_reviews'] == [42]; assert response.status_code == 302; assert response.url == '/orga/review/next/' | L695→L700 (Sai); L700→L701 (Đúng) | Pass |
| V2-182-WB-03 | P3 | `test_review_submission_post_delegates_to_super` | rf = RequestFactory(); request = rf.post('/orga/review/S1/', {'review_submit': 'save'}); view = ReviewSubmission() (+2 thiết lập) | assert view.post(request) == 'super-post' | L695→L700 (Sai); L700→L706 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_182_ReviewSubmission_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_182_ReviewSubmission_post.py
# U216 (ReviewSubmission.post) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db import transaction
from django.test import RequestFactory
from pretalx.orga.views import review as review_views
from pretalx.orga.views.review import (
    BulkReview,
    BulkTagging,
    ReviewAssignment,
    ReviewDashboard,
    ReviewSubmission,
)


pytestmark = pytest.mark.unit

@pytest.fixture
def noop_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: None)

def _patch_super_method(monkeypatch, cls, method_name, replacement):
    for base in cls.__mro__[1:]:
        if method_name in base.__dict__:
            monkeypatch.setattr(base, method_name, replacement)
            return
    raise AssertionError(f"{method_name} not found in MRO of {cls.__name__}")

def _make_dashboard_submission(code, *, speakers=()):
    return SimpleNamespace(
        code=code,
        speakers=SimpleNamespace(all=lambda: list(speakers)),
    )

class _DummySubmissionQuery:
    def __init__(self, mapping):
        self._mapping = mapping

    def filter(self, **kwargs):
        return self

    def with_display_data(self):
        return self

    def with_sorted_speakers(self):
        return self

    def get(self, *, code):
        if code == "VALERR":
            raise ValueError("bad code")
        if code not in self._mapping:
            raise review_views.Submission.DoesNotExist()
        return self._mapping[code]

def _make_bulk_review_view(submission, *, htmx=False, categories=()):
    rf = RequestFactory()
    headers = {"HTTP_HX_REQUEST": "true"} if htmx else {}
    request = rf.post(
        "/orga/review/bulk/",
        {"_submission": submission.code if submission else "NONE"},
        **headers,
    )
    request.user = SimpleNamespace(pk=1)
    request.event = SimpleNamespace(
        reviews=SimpleNamespace(
            filter=lambda **kw: SimpleNamespace(
                prefetch_related=lambda *a: SimpleNamespace(first=lambda: None)
            )
        )
    )
    view = BulkReview()
    view.request = request
    view.categories = list(categories)
    view.can_view_speakers = True
    view.submissions = SimpleNamespace(
        filter=lambda **kw: SimpleNamespace(first=lambda: submission)
    )
    return view, request


def test_review_submission_post_abstain(monkeypatch):
    rf = RequestFactory()
    request = rf.post("/orga/review/S1/", {"review_submit": "abstain"})
    request.user = SimpleNamespace(pk=1)
    view = ReviewSubmission()
    view.request = request
    view.submission = SimpleNamespace(pk=10)
    view.get_success_url = lambda: "/orga/review/next/"
    calls = []
    monkeypatch.setattr(
        review_views.Review.objects,
        "get_or_create",
        lambda **kw: calls.append(kw),
    )

    response = view.post(request)

    assert calls == [{"user": request.user, "submission": view.submission}]
    assert response.status_code == 302
    assert response.url == "/orga/review/next/"


def test_review_submission_post_skip_for_now():
    rf = RequestFactory()
    request = rf.post("/orga/review/S1/", {"review_submit": "skip_for_now"})
    request.event = SimpleNamespace(slug="conf")
    request.session = {}
    view = ReviewSubmission()
    view.request = request
    view.submission = SimpleNamespace(pk=42)
    view.get_success_url = lambda: "/orga/review/next/"

    response = view.post(request)

    assert request.session["conf_ignored_reviews"] == [42]
    assert response.status_code == 302
    assert response.url == "/orga/review/next/"


def test_review_submission_post_delegates_to_super(monkeypatch):
    rf = RequestFactory()
    request = rf.post("/orga/review/S1/", {"review_submit": "save"})
    view = ReviewSubmission()
    view.request = request
    _patch_super_method(
        monkeypatch, ReviewSubmission, "post", lambda self, req, *a, **kw: "super-post"
    )

    assert view.post(request) == "super-post"
```
