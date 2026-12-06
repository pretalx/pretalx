# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-120` (`ReviewSubmission.form_valid`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/review.py` (dòng 679–691)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_120_ReviewSubmission_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-120-WB-01 | `START → 1 → 2 → EXIT` | L680→L681 (Đúng) |
| P2 | V2-120-WB-02 | `START → 1 → 3 → 4 → EXIT` | L680→L683 (Sai); L683→L684 (Đúng) |
| P3 | V2-120-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L680→L683 (Sai); L683→L686 (Sai); L689→L690 (Đúng) |
| P4 | V2-120-WB-04 | `START → 1 → 3 → 5 → 7 → EXIT` | L680→L683 (Sai); L683→L686 (Sai); L689→L691 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-120-WB-01 | P1 | `test_review_submission_form_valid_invalid_qform` | view = ReviewSubmission(); view.request = SimpleNamespace(); view.qform = SimpleNamespace(is_valid=lambda: False) (+3 thiết lập) | assert view.form_valid(form) == ('invalid', form); assert len(error_msgs) == 1 | L680→L681 (Đúng) | Pass |
| V2-120-WB-02 | P2 | `test_review_submission_form_valid_invalid_tags_form` | view = ReviewSubmission(); view.request = SimpleNamespace(); view.qform = SimpleNamespace(is_valid=lambda: True) (+4 thiết lập) | assert view.form_valid(form) == ('invalid', form); assert len(error_msgs) == 1 | L680→L683 (Sai); L683→L684 (Đúng) | Pass |
| V2-120-WB-03 | P3 | `test_review_submission_form_valid_saves_qform_and_optional_tags[True]` | Tham số (has_tags_form) = True; saved = []; view = ReviewSubmission(); view.request = SimpleNamespace() (+5 thiết lập) | assert result == 'super-valid'; assert view.qform.review is form.instance; assert saved == (['qform', 'tags'] if has_tags_form else ['qform']) | L680→L683 (Sai); L683→L686 (Sai); L689→L690 (Đúng) | Pass |
| V2-120-WB-04 | P4 | `test_review_submission_form_valid_saves_qform_and_optional_tags[False]` | Tham số (has_tags_form) = False; saved = []; view = ReviewSubmission(); view.request = SimpleNamespace() (+5 thiết lập) | assert result == 'super-valid'; assert view.qform.review is form.instance; assert saved == (['qform', 'tags'] if has_tags_form else ['qform']) | L680→L683 (Sai); L683→L686 (Sai); L689→L691 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_120_ReviewSubmission_form_valid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_120_ReviewSubmission_form_valid.py
# U215 (ReviewSubmission.form_valid) — Bộ test Hộp trắng (C2)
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


def test_review_submission_form_valid_invalid_qform(monkeypatch):
    view = ReviewSubmission()
    view.request = SimpleNamespace()
    view.qform = SimpleNamespace(is_valid=lambda: False)
    error_msgs = []
    monkeypatch.setattr(
        review_views.messages, "error", lambda req, msg: error_msgs.append(msg)
    )
    _patch_super_method(
        monkeypatch, ReviewSubmission, "form_invalid", lambda self, f: ("invalid", f)
    )
    form = SimpleNamespace()

    assert view.form_valid(form) == ("invalid", form)
    assert len(error_msgs) == 1


def test_review_submission_form_valid_invalid_tags_form(monkeypatch):
    view = ReviewSubmission()
    view.request = SimpleNamespace()
    view.qform = SimpleNamespace(is_valid=lambda: True)
    view.tags_form = SimpleNamespace(is_valid=lambda: False)
    error_msgs = []
    monkeypatch.setattr(
        review_views.messages, "error", lambda req, msg: error_msgs.append(msg)
    )
    _patch_super_method(
        monkeypatch, ReviewSubmission, "form_invalid", lambda self, f: ("invalid", f)
    )
    form = SimpleNamespace()

    assert view.form_valid(form) == ("invalid", form)
    assert len(error_msgs) == 1


@pytest.mark.parametrize("has_tags_form", (True, False))
def test_review_submission_form_valid_saves_qform_and_optional_tags(
    monkeypatch, has_tags_form
):
    saved = []
    view = ReviewSubmission()
    view.request = SimpleNamespace()
    view.qform = SimpleNamespace(
        is_valid=lambda: True,
        review=None,
        save=lambda: saved.append("qform"),
    )
    view.tags_form = (
        SimpleNamespace(is_valid=lambda: True, save=lambda: saved.append("tags"))
        if has_tags_form
        else None
    )
    _patch_super_method(
        monkeypatch, ReviewSubmission, "form_valid", lambda self, f: "super-valid"
    )
    form = SimpleNamespace(instance=SimpleNamespace(pk=77))

    result = view.form_valid(form)

    assert result == "super-valid"
    assert view.qform.review is form.instance
    assert saved == (["qform", "tags"] if has_tags_form else ["qform"])
```
