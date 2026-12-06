# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-026` (`BulkTagging.post`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/review.py` (dòng 409–450)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_026_BulkTagging_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 19`, `E = 25`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-026-WB-01 | `START → 1 → 3 → 5 → 6 → 11 → 15 → 17 → EXIT` | L410→L414 (Sai); L422→L426 (Sai); L428→L435 (thoát vòng lặp); L435→L447 (Sai); L448→L450 (Sai) |
| P2 | V2-026-WB-02 | `START → 1 → 2 → EXIT` | L410→L411 (Đúng) |
| P3 | V2-026-WB-03 | `START → 1 → 3 → 4 → EXIT` | L410→L414 (Sai); L422→L423 (Đúng) |
| P4 | V2-026-WB-04 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 10 → 6 → 11 → 12 → 13 → 15 → 16 → EXIT` | L410→L414 (Sai); L422→L426 (Sai); L428→L429 (lặp); L428→L435 (thoát vòng lặp); L429→L430 (Đúng); L435→L436 (Đúng); L436→L437 (Đúng); L448→L449 (Đúng) |
| P5 | V2-026-WB-05 | `START → 1 → 3 → 5 → 6 → 7 → 9 → 10 → 6 → 11 → 12 → 14 → 15 → 17 → EXIT` | L410→L414 (Sai); L422→L426 (Sai); L428→L429 (lặp); L428→L435 (thoát vòng lặp); L429→L432 (Sai); L435→L436 (Đúng); L436→L441 (Sai); L448→L450 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-026-WB-01 | P1 | `test_bulk_tagging_post_zero_matching_submissions` | rf = RequestFactory(); request = rf.post('/orga/review/tags/', {'s-MISSING': 'on'}); view = BulkTagging() (+4 thiết lập) | assert view.post(request) == 'get-zero'; assert success_msgs == [] | L410→L414 (Sai); L422→L426 (Sai); L428→L435 (thoát vòng lặp); L435→L447 (Sai); L448→L450 (Sai) | Pass |
| V2-026-WB-02 | P2 | `test_bulk_tagging_post_invalid_form` | rf = RequestFactory(); request = rf.post('/orga/review/tags/'); view = BulkTagging() (+3 thiết lập) | assert view.post(request) == 'get-invalid'; assert len(error_msgs) == 1 | L410→L411 (Đúng) | Pass |
| V2-026-WB-03 | P3 | `test_bulk_tagging_post_no_submissions_selected` | rf = RequestFactory(); request = rf.post('/orga/review/tags/', {'other': 'on', 's-A': 'off'}); view = BulkTagging() (+3 thiết lập) | assert view.post(request) == 'get-empty'; assert len(warning_msgs) == 1 | L410→L414 (Sai); L422→L423 (Đúng) | Pass |
| V2-026-WB-04 | P4 | `test_bulk_tagging_post_applies_tags_and_redirects_or_renders[add]` | Tham số (action) = 'add'; rf = RequestFactory(); request = rf.post('/orga/review/tags/', {'s-S1': 'on'}); added = [] (+8 thiết lập) | assert added == ['t1']; assert 'Added tags to 1 proposals.' in success_msgs[0]; assert result.status_code == 302 (+4 assert) | L410→L414 (Sai); L422→L426 (Sai); L428→L429 (lặp); L428→L435 (thoát vòng lặp); L429→L430 (Đúng); L435→L436 (Đúng); L436→L437 (Đúng); L448→L449 (Đúng) | Pass |
| V2-026-WB-05 | P5 | `test_bulk_tagging_post_applies_tags_and_redirects_or_renders[remove]` | Tham số (action) = 'remove'; rf = RequestFactory(); request = rf.post('/orga/review/tags/', {'s-S1': 'on'}); added = [] (+8 thiết lập) | assert added == ['t1']; assert 'Added tags to 1 proposals.' in success_msgs[0]; assert result.status_code == 302 (+4 assert) | L410→L414 (Sai); L422→L426 (Sai); L428→L429 (lặp); L428→L435 (thoát vòng lặp); L429→L432 (Sai); L435→L436 (Đúng); L436→L441 (Sai); L448→L450 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_026_BulkTagging_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_026_BulkTagging_post.py
# U099 (BulkTagging.post) — Bộ test Hộp trắng (C2)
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


def test_bulk_tagging_post_invalid_form(monkeypatch, noop_atomic):
    rf = RequestFactory()
    request = rf.post("/orga/review/tags/")
    view = BulkTagging()
    view.tag_form = SimpleNamespace(is_valid=lambda: False)
    view.get = lambda req, *a, **kw: "get-invalid"
    error_msgs = []
    monkeypatch.setattr(
        review_views.messages, "error", lambda req, msg: error_msgs.append(msg)
    )

    assert view.post(request) == "get-invalid"
    assert len(error_msgs) == 1


def test_bulk_tagging_post_no_submissions_selected(monkeypatch, noop_atomic):
    rf = RequestFactory()
    request = rf.post("/orga/review/tags/", {"other": "on", "s-A": "off"})
    view = BulkTagging()
    view.tag_form = SimpleNamespace(
        is_valid=lambda: True,
        cleaned_data={"tags": ["t1"], "action": "add"},
    )
    view.get = lambda req, *a, **kw: "get-empty"
    warning_msgs = []
    monkeypatch.setattr(
        review_views.messages, "warning", lambda req, msg: warning_msgs.append(msg)
    )

    assert view.post(request) == "get-empty"
    assert len(warning_msgs) == 1


@pytest.mark.parametrize("action", ("add", "remove"))
def test_bulk_tagging_post_applies_tags_and_redirects_or_renders(
    monkeypatch, noop_atomic, action
):
    rf = RequestFactory()
    request = rf.post("/orga/review/tags/", {"s-S1": "on"})
    added = []
    removed = []
    sub = SimpleNamespace(
        tags=SimpleNamespace(
            add=lambda *t: added.extend(t),
            remove=lambda *t: removed.extend(t),
        )
    )
    view = BulkTagging()
    view.tag_form = SimpleNamespace(
        is_valid=lambda: True,
        cleaned_data={"tags": ["t1"], "action": action},
    )
    view.submissions = SimpleNamespace(filter=lambda **kw: [sub])
    view.get = lambda req, *a, **kw: "get-done"
    success_msgs = []
    monkeypatch.setattr(
        review_views.messages,
        "success",
        lambda req, msg: success_msgs.append(str(msg)),
    )
    monkeypatch.setattr(
        review_views,
        "get_next_url",
        lambda req: "/orga/next/" if action == "add" else None,
    )

    result = view.post(request)

    if action == "add":
        assert added == ["t1"]
        assert "Added tags to 1 proposals." in success_msgs[0]
        assert result.status_code == 302
        assert result.url == "/orga/next/"
    else:
        assert removed == ["t1"]
        assert "Removed tags from 1 proposals." in success_msgs[0]
        assert result == "get-done"


def test_bulk_tagging_post_zero_matching_submissions(monkeypatch, noop_atomic):
    rf = RequestFactory()
    request = rf.post("/orga/review/tags/", {"s-MISSING": "on"})
    view = BulkTagging()
    view.tag_form = SimpleNamespace(
        is_valid=lambda: True,
        cleaned_data={"tags": ["t1"], "action": "add"},
    )
    view.submissions = SimpleNamespace(filter=lambda **kw: [])
    view.get = lambda req, *a, **kw: "get-zero"
    success_msgs = []
    monkeypatch.setattr(
        review_views.messages, "success", lambda req, msg: success_msgs.append(msg)
    )
    monkeypatch.setattr(review_views, "get_next_url", lambda req: None)

    assert view.post(request) == "get-zero"
    assert success_msgs == []
```
