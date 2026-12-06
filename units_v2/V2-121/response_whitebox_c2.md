# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-121` (`ReviewAssignment.get_form`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/review.py` (dòng 892–915)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_121_ReviewAssignment_get_form.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-121-WB-01 | `START → 1 → 2 → 4 → 8 → EXIT` | L893→L894 (Đúng); L898→L908 (Sai) |
| P2 | V2-121-WB-02 | `START → 1 → 3 → 4 → 8 → EXIT` | L893→L896 (Sai); L898→L908 (Sai) |
| P3 | V2-121-WB-03 | `START → 1 → 2 → 4 → 5 → 6 → 8 → EXIT` | L893→L894 (Đúng); L898→L899 (Đúng); L900→L901 (Đúng) |
| P4 | V2-121-WB-04 | `START → 1 → 3 → 4 → 5 → 7 → 8 → EXIT` | L893→L896 (Sai); L898→L899 (Đúng); L900→L905 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-121-WB-01 | P1 | `test_c2_submission_non_htmx_get` | view = _make_view('submission', 'GET'); name, args, kwargs = ReviewAssignment.get_form(view) | assert name == 'ReviewerForProposalForm'; assert args == (None,); assert kwargs['files'] is None (+1 assert) | L893→L894 (Đúng); L898→L908 (Sai) | Pass |
| V2-121-WB-02 | P2 | `test_c2_reviewer_non_htmx_post` | view = _make_view('reviewer', 'POST', post={'k': 'v'}); name, args, kwargs = ReviewAssignment.get_form(view) | assert name == 'ProposalForReviewerForm'; assert args == ({'k': 'v'},); assert kwargs['files'] == {'file': 'bin'} (+1 assert) | L893→L896 (Sai); L898→L908 (Sai) | Pass |
| V2-121-WB-03 | P3 | `test_c2_submission_htmx` | view = _make_view('submission', 'POST', post={'_field': 'ABC'}); name, _, kwargs = ReviewAssignment.get_form(view) | assert name == 'ReviewerForProposalForm'; assert kwargs['submissions'] == ('sub_qs', {'code': 'ABC'}) | L893→L894 (Đúng); L898→L899 (Đúng); L900→L901 (Đúng) | Pass |
| V2-121-WB-04 | P4 | `test_c2_reviewer_htmx` | view = _make_view('reviewer', 'POST', post={'_field': 'XYZ'}); name, _, kwargs = ReviewAssignment.get_form(view) | assert name == 'ProposalForReviewerForm'; assert kwargs['reviewers'] == ('rev_qs', {'code': 'XYZ'}) | L893→L896 (Sai); L898→L899 (Đúng); L900→L905 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_121_ReviewAssignment_get_form.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_121_ReviewAssignment_get_form.py
# V2-121 (ReviewAssignment.get_form) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest

from pretalx.orga.views import review as review_views
from pretalx.orga.views.review import ReviewAssignment

pytestmark = pytest.mark.unit


@pytest.fixture
def stub_forms(monkeypatch):
    monkeypatch.setattr(
        review_views,
        "ReviewerForProposalForm",
        lambda *args, **kwargs: ("ReviewerForProposalForm", args, kwargs),
    )
    monkeypatch.setattr(
        review_views,
        "ProposalForReviewerForm",
        lambda *args, **kwargs: ("ProposalForReviewerForm", args, kwargs),
    )


def _make_view(form_type, method, post=None):
    event = SimpleNamespace(
        submissions=SimpleNamespace(filter=lambda **kw: ("sub_qs", kw)),
        reviewers=SimpleNamespace(filter=lambda **kw: ("rev_qs", kw)),
    )
    request = SimpleNamespace(
        method=method, POST=post or {}, FILES={"file": "bin"}, event=event
    )
    return SimpleNamespace(
        form_type=form_type, request=request, review_mapping={"x": 1}
    )


def test_c2_submission_non_htmx_get(monkeypatch, stub_forms):
    """Phủ nhánh L893→L894 (Đúng) và L898→L908 (Sai), method != POST."""
    monkeypatch.setattr(review_views, "is_htmx", lambda req: False)
    view = _make_view("submission", "GET")
    name, args, kwargs = ReviewAssignment.get_form(view)
    assert name == "ReviewerForProposalForm"
    assert args == (None,)
    assert kwargs["files"] is None
    assert "submissions" not in kwargs


def test_c2_reviewer_non_htmx_post(monkeypatch, stub_forms):
    """Phủ nhánh L893→L896 (Sai) và L898→L908 (Sai), method == POST."""
    monkeypatch.setattr(review_views, "is_htmx", lambda req: False)
    view = _make_view("reviewer", "POST", post={"k": "v"})
    name, args, kwargs = ReviewAssignment.get_form(view)
    assert name == "ProposalForReviewerForm"
    assert args == ({"k": "v"},)
    assert kwargs["files"] == {"file": "bin"}
    assert "reviewers" not in kwargs


def test_c2_submission_htmx(monkeypatch, stub_forms):
    """Phủ nhánh L893→L894 (Đúng), L898→L899 (Đúng), L900→L901 (Đúng)."""
    monkeypatch.setattr(review_views, "is_htmx", lambda req: True)
    view = _make_view("submission", "POST", post={"_field": "ABC"})
    name, _, kwargs = ReviewAssignment.get_form(view)
    assert name == "ReviewerForProposalForm"
    assert kwargs["submissions"] == ("sub_qs", {"code": "ABC"})


def test_c2_reviewer_htmx(monkeypatch, stub_forms):
    """Phủ nhánh L893→L896 (Sai), L898→L899 (Đúng), L900→L905 (Sai)."""
    monkeypatch.setattr(review_views, "is_htmx", lambda req: True)
    view = _make_view("reviewer", "POST", post={"_field": "XYZ"})
    name, _, kwargs = ReviewAssignment.get_form(view)
    assert name == "ProposalForReviewerForm"
    assert kwargs["reviewers"] == ("rev_qs", {"code": "XYZ"})
```
