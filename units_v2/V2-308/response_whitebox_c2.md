# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-308` (`ReviewerForProposalForm.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/forms/review.py` (dòng 82–96)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_308_ReviewerForProposalForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-308-WB-01 | `START → 1 → 2 → EXIT` | L85→thoát hàm (thoát vòng lặp) |
| P2 | V2-308-WB-02 | `START → 1 → 2 → 3 → 2 → EXIT` | L85→L86 (lặp); L85→thoát hàm (thoát vòng lặp) |
| P3 | V2-308-WB-03 | `START → 1 → 2 → 3 → 2 → EXIT` | L85→L86 (lặp); L85→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-308-WB-01 | P1 | `test_V2_308_C2_loop_zero_iterations` | form = _init_form(monkeypatch, [], {}) | assert form._review_choices_by_track == {}; assert form.fields == {} | L85→thoát hàm (thoát vòng lặp) | Pass |
| V2-308-WB-02 | P2 | `test_V2_308_C2_loop_one_iteration` | s1 = SimpleNamespace(id=1, code='S1', title='One', track='A'); form = _init_form(monkeypatch, [s1], {1: [99]}) | assert list(form.fields.keys()) == ['S1']; assert isinstance(form.fields['S1'], forms.MultipleChoiceField); assert form.fields['S1'].initial == [99] | L85→L86 (lặp); L85→thoát hàm (thoát vòng lặp) | Pass |
| V2-308-WB-03 | P3 | `test_V2_308_C2_loop_two_iterations` | s1 = SimpleNamespace(id=1, code='S1', title='One', track='A'); s2 = SimpleNamespace(id=2, code='S2', title='Two', track='B'); form = _init_form(monkeypatch, [s1, s2], {1: [10]}) | assert list(form.fields.keys()) == ['S1', 'S2']; assert form.fields['S1'].initial == [10]; assert form.fields['S2'].initial == [] | L85→L86 (lặp); L85→thoát hàm (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_308_ReviewerForProposalForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_308_ReviewerForProposalForm___init.py
# V2-308 (ReviewerForProposalForm.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django import forms

from pretalx.orga.forms.review import ReviewAssignmentForm, ReviewerForProposalForm

pytestmark = pytest.mark.unit


def _init_form(monkeypatch, submissions, mapping):
    def fake_super_init(self, *args, **kwargs):
        self.submissions = list(submissions)
        self.review_mapping = {"submission_to_assigned_reviewers": dict(mapping)}
        self.fields = {}

    monkeypatch.setattr(ReviewAssignmentForm, "__init__", fake_super_init)
    monkeypatch.setattr(
        ReviewerForProposalForm,
        "get_review_choices_by_track",
        lambda self, track: [(1, f"Rev-{track}")],
    )

    form = ReviewerForProposalForm.__new__(ReviewerForProposalForm)
    ReviewerForProposalForm.__init__(form)
    return form


def test_V2_308_C2_loop_zero_iterations(monkeypatch):
    """Phủ nhánh L85->thoát hàm (0 lần lặp)."""
    form = _init_form(monkeypatch, [], {})
    assert form._review_choices_by_track == {}
    assert form.fields == {}


def test_V2_308_C2_loop_one_iteration(monkeypatch):
    """Phủ nhánh L85->L86 (lặp 1 lần rồi thoát)."""
    s1 = SimpleNamespace(id=1, code="S1", title="One", track="A")
    form = _init_form(monkeypatch, [s1], {1: [99]})

    assert list(form.fields.keys()) == ["S1"]
    assert isinstance(form.fields["S1"], forms.MultipleChoiceField)
    assert form.fields["S1"].initial == [99]


def test_V2_308_C2_loop_two_iterations(monkeypatch):
    """Phủ nhánh L85->L86 (lặp 2 lần: 1 có mapping, 1 không có mapping)."""
    s1 = SimpleNamespace(id=1, code="S1", title="One", track="A")
    s2 = SimpleNamespace(id=2, code="S2", title="Two", track="B")
    form = _init_form(monkeypatch, [s1, s2], {1: [10]})

    assert list(form.fields.keys()) == ["S1", "S2"]
    assert form.fields["S1"].initial == [10]
    assert form.fields["S2"].initial == []
```
