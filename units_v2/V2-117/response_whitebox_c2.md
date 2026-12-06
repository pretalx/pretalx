# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-117` (`ReviewAssignmentForm.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/forms/review.py` (dòng 36–70)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_117_ReviewAssignmentForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-117-WB-01 | `START → 1 → 2 → 3 → 4 → 2 → 7 → EXIT ; START → 1 → 2 → 3 → 6 → 2 → 7 → EXIT ; START → 1 → 2 → 3 → 4 → 5 → 4 → 2 → 7 → EXIT` | L62→L65 (lặp); L62→L70 (thoát vòng lặp); L65→L66 (Đúng); L65→L69 (Sai); L66→L62 (thoát vòng lặp); L66→L67 (lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-117-WB-01 | P1 | `test_review_assignment_form_init_uses_event_defaults_and_groups_teams` | reviewer_a = 'Alice'; reviewer_b = 'Bob'; track = 'Security' (+4 thiết lập) | assert form.review_mapping == {}; assert form.reviewers.ordered_by == 'name'; assert form.submissions.ordered_by == 'title' (+2 assert) | L62→L65 (lặp); L62→L70 (thoát vòng lặp); L65→L66 (Đúng); L65→L69 (Sai); L66→L62 (thoát vòng lặp); L66→L67 (lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_117_ReviewAssignmentForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_117_ReviewAssignmentForm___init.py
# U166 (ReviewAssignmentForm.__init__) — Bộ test Hộp trắng (C2)
import io
from types import SimpleNamespace
import pytest
from django import forms
from pretalx.orga.forms import review as review_forms


pytestmark = pytest.mark.unit

class _DummyQuerySet:
    def __init__(self, items=None):
        self._items = list(items or [])
        self.ordered_by = None
        self.prefetched = []
        self.selected = []

    def order_by(self, field):
        self.ordered_by = field
        return self

    def prefetch_related(self, *fields):
        self.prefetched.extend(fields)
        return self

    def select_related(self, *fields):
        self.selected.extend(fields)
        return self

    def exists(self):
        return bool(self._items)

    def all(self):
        return list(self._items)

    def __iter__(self):
        return iter(self._items)


def test_review_assignment_form_init_uses_event_defaults_and_groups_teams(monkeypatch):
    reviewer_a = "Alice"
    reviewer_b = "Bob"
    track = "Security"
    team_limited = SimpleNamespace(
        limit_tracks=_DummyQuerySet([track]),
        members=_DummyQuerySet([reviewer_a]),
    )
    team_unlimited = SimpleNamespace(
        limit_tracks=_DummyQuerySet([]),
        members=_DummyQuerySet([reviewer_b]),
    )
    event = SimpleNamespace(
        reviewers=_DummyQuerySet([reviewer_a, reviewer_b]),
        submissions=_DummyQuerySet([SimpleNamespace(title="Talk 1")]),
    )
    monkeypatch.setattr(
        review_forms,
        "event_reviewer_teams",
        lambda ev: _DummyQuerySet([team_limited, team_unlimited]),
    )

    form = review_forms.ReviewAssignmentForm(event=event)

    assert form.review_mapping == {}
    assert form.reviewers.ordered_by == "name"
    assert form.submissions.ordered_by == "title"
    assert form.reviewers_by_track[track] == {reviewer_a}
    assert form.reviewers_by_track[None] == {reviewer_b}
```
