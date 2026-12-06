# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-095` (`submissions_for_reviewer`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 331–343)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_095_submissions_for_reviewer.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-095-WB-01 | `START → 1 → 2 → EXIT` | L332→L333 (Đúng) |
| P2 | V2-095-WB-02 | `START → 1 → 2 → EXIT` | L332→L333 (Đúng) |
| P3 | V2-095-WB-03 | `START → 1 → 3 → 4 → 5 → 7 → 8 → 9 → EXIT` | L332→L334 (Sai); L334→L335 (Đúng); L338→L340 (Sai); L341→L342 (Đúng) |
| P4 | V2-095-WB-04 | `START → 1 → 3 → 5 → 6 → EXIT` | L332→L334 (Sai); L334→L336 (Sai); L338→L339 (Đúng) |
| P5 | V2-095-WB-05 | `START → 1 → 3 → 5 → 7 → 9 → EXIT` | L332→L334 (Sai); L334→L336 (Sai); L338→L340 (Sai); L341→L343 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-095-WB-01 | P1 | `test_c2_L332_true_anonymous` | empty = ChainQuerySet(); event = SimpleNamespace(submissions=SimpleNamespace(none=MagicMock(return_value=empty))); user = SimpleNamespace(is_anonymous=True, get_permissions_for_event=MagicMock()) | assert submissions_for_reviewer(ChainQuerySet(), event, user) is empty | L332→L333 (Đúng) | Pass |
| V2-095-WB-02 | P2 | `test_c2_L332_true_missing_permission` | empty = ChainQuerySet(); event = SimpleNamespace(submissions=SimpleNamespace(none=MagicMock(return_value=empty))); user = SimpleNamespace(is_anonymous=False, get_permissions_for_event=MagicMock(return_val… | assert submissions_for_reviewer(ChainQuerySet(), event, user) is empty | L332→L333 (Đúng) | Pass |
| V2-095-WB-03 | P3 | `test_c2_L332_false_L334_true_L338_false_L341_true` | empty = ChainQuerySet(); event = SimpleNamespace(active_review_phase=None, submissions=SimpleNamespace(none=MagicM…; user = SimpleNamespace(is_anonymous=False, get_permissions_for_event=MagicMock(return_val… (+1 thiết l… | assert res is empty; assert empty.ops == [('exclude', {'speakers__user': user}), ('filter', {'track__in': ['track_a']})] | L332→L334 (Sai); L334→L335 (Đúng); L338→L340 (Sai); L341→L342 (Đúng) | Pass |
| V2-095-WB-04 | P4 | `test_c2_L334_false_L338_true` | qs = ChainQuerySet(); event = SimpleNamespace(active_review_phase=SimpleNamespace(proposal_visibility='assigned…; user = SimpleNamespace(is_anonymous=False, get_permissions_for_event=MagicMock(return_val… (+1 thiết lập) | assert res is qs; assert qs.ops == [('exclude', {'speakers__user': user}), ('filter', {'is_assigned__gte': 1})] | L332→L334 (Sai); L334→L336 (Sai); L338→L339 (Đúng) | Pass |
| V2-095-WB-05 | P5 | `test_c2_L334_false_L338_false_L341_false` | qs = ChainQuerySet(); event = SimpleNamespace(active_review_phase=SimpleNamespace(proposal_visibility='all'), s…; user = SimpleNamespace(is_anonymous=False, get_permissions_for_event=MagicMock(return_val… (+1 thiết lập) | assert res is qs; assert qs.ops == [('exclude', {'speakers__user': user})] | L332→L334 (Sai); L334→L336 (Sai); L338→L340 (Sai); L341→L343 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_095_submissions_for_reviewer.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_095_submissions_for_reviewer.py
# V2-095 (submissions_for_reviewer) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.submission.domain.queries import submission as sub_query_module
from pretalx.submission.domain.queries.submission import submissions_for_reviewer

pytestmark = pytest.mark.unit


class ChainQuerySet:
    def __init__(self):
        self.ops = []

    def exclude(self, **kwargs):
        self.ops.append(("exclude", kwargs))
        return self

    def filter(self, **kwargs):
        self.ops.append(("filter", kwargs))
        return self


def test_c2_L332_true_anonymous():
    """Phủ nhánh L332->L333 (Đúng qua is_anonymous=True)."""
    empty = ChainQuerySet()
    event = SimpleNamespace(submissions=SimpleNamespace(none=MagicMock(return_value=empty)))
    user = SimpleNamespace(is_anonymous=True, get_permissions_for_event=MagicMock())

    assert submissions_for_reviewer(ChainQuerySet(), event, user) is empty


def test_c2_L332_true_missing_permission():
    """Phủ nhánh L332->L333 (Đúng qua không có quyền is_reviewer)."""
    empty = ChainQuerySet()
    event = SimpleNamespace(submissions=SimpleNamespace(none=MagicMock(return_value=empty)))
    user = SimpleNamespace(
        is_anonymous=False,
        get_permissions_for_event=MagicMock(return_value=set()),
    )

    assert submissions_for_reviewer(ChainQuerySet(), event, user) is empty


def test_c2_L332_false_L334_true_L338_false_L341_true(monkeypatch):
    """Phủ nhánh L332->L334 (Sai), L334->L335 (Đúng), L338->L340 (Sai), L341->L342 (Đúng)."""
    empty = ChainQuerySet()
    event = SimpleNamespace(
        active_review_phase=None,
        submissions=SimpleNamespace(none=MagicMock(return_value=empty)),
    )
    user = SimpleNamespace(
        is_anonymous=False,
        get_permissions_for_event=MagicMock(return_value={"is_reviewer"}),
        get_reviewer_tracks=MagicMock(return_value=["track_a"]),
    )
    monkeypatch.setattr(sub_query_module, "annotate_assigned_reviews", lambda q, e, u: q)

    res = submissions_for_reviewer(ChainQuerySet(), event, user)

    assert res is empty
    assert empty.ops == [
        ("exclude", {"speakers__user": user}),
        ("filter", {"track__in": ["track_a"]}),
    ]


def test_c2_L334_false_L338_true(monkeypatch):
    """Phủ nhánh L334->L336 (Sai) và L338->L339 (Đúng)."""
    qs = ChainQuerySet()
    event = SimpleNamespace(
        active_review_phase=SimpleNamespace(proposal_visibility="assigned"),
        submissions=SimpleNamespace(none=MagicMock()),
    )
    user = SimpleNamespace(
        is_anonymous=False,
        get_permissions_for_event=MagicMock(return_value={"is_reviewer"}),
        get_reviewer_tracks=MagicMock(),
    )
    monkeypatch.setattr(sub_query_module, "annotate_assigned_reviews", lambda q, e, u: q)

    res = submissions_for_reviewer(qs, event, user)

    assert res is qs
    assert qs.ops == [
        ("exclude", {"speakers__user": user}),
        ("filter", {"is_assigned__gte": 1}),
    ]


def test_c2_L334_false_L338_false_L341_false(monkeypatch):
    """Phủ nhánh L334->L336 (Sai), L338->L340 (Sai), L341->L343 (Sai)."""
    qs = ChainQuerySet()
    event = SimpleNamespace(
        active_review_phase=SimpleNamespace(proposal_visibility="all"),
        submissions=SimpleNamespace(none=MagicMock()),
    )
    user = SimpleNamespace(
        is_anonymous=False,
        get_permissions_for_event=MagicMock(return_value={"is_reviewer"}),
        get_reviewer_tracks=MagicMock(return_value=None),
    )
    monkeypatch.setattr(sub_query_module, "annotate_assigned_reviews", lambda q, e, u: q)

    res = submissions_for_reviewer(qs, event, user)

    assert res is qs
    assert qs.ops == [("exclude", {"speakers__user": user})]
```
