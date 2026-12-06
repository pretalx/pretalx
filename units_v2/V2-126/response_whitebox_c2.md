# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-126` (`QuestionOrgaForm.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 440–461)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_126_QuestionOrgaForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 13`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-126-WB-01 | `START → 1 → 3 → 5 → 6 → 8 → 9 → EXIT` | L448→L450 (Sai); L450→L453 (Sai); L454→L460 (Sai) |
| P2 | V2-126-WB-02 | `START → 1 → 2 → 3 → 4 → 6 → 7 → 9 → EXIT` | L448→L449 (Đúng); L450→L451 (Đúng); L454→L458 (Đúng) |
| P3 | V2-126-WB-03 | `START → 1 → 3 → 4 → 6 → 7 → 9 → EXIT` | L448→L450 (Sai); L450→L451 (Đúng); L454→L458 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-126-WB-01 | P1 | `test_c2_submission_with_tracks_and_subtypes` | event = _make_event(has_active_tracks=True, sub_type_count=1); inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None); form = QuestionOrgaForm(event=event, instance=inst) | assert 'is_visible_to_reviewers' in form.fields; assert form.fields['tracks'].queryset == 'tracks_qs'; assert form.fields['submission_types'].queryset == 'subtypes_qs' (+1 assert) | L448→L450 (Sai); L450→L453 (Sai); L454→L460 (Sai) | Pass |
| V2-126-WB-02 | P2 | `test_c2_reviewer_pops_all_three` | event = _make_event(has_active_tracks=True, sub_type_count=1); inst = SimpleNamespace(target=QuestionTarget.REVIEWER, event=None); form = QuestionOrgaForm(event=event, instance=inst) | assert 'is_visible_to_reviewers' not in form.fields; assert 'tracks' not in form.fields; assert 'submission_types' not in form.fields (+1 assert) | L448→L449 (Đúng); L450→L451 (Đúng); L454→L458 (Đúng) | Pass |
| V2-126-WB-03 | P3 | `test_c2_submission_without_tracks_and_without_subtypes` | event = _make_event(has_active_tracks=False, sub_type_count=0); inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None); form = QuestionOrgaForm(event=event, instance=inst) | assert 'is_visible_to_reviewers' in form.fields; assert 'tracks' not in form.fields; assert 'submission_types' not in form.fields | L448→L450 (Sai); L450→L451 (Đúng); L454→L458 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_126_QuestionOrgaForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_126_QuestionOrgaForm___init.py
# V2-126 (QuestionOrgaForm.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest

from pretalx.submission.interfaces.forms.question import QuestionOrgaForm
from pretalx.submission.models import QuestionTarget

pytestmark = pytest.mark.unit


@pytest.fixture
def stub_super_init(monkeypatch):
    def fake_init(self, *args, **kwargs):
        self.instance = kwargs["instance"]
        self.fields = {
            "icon": SimpleNamespace(required=True),
            "identifier": SimpleNamespace(required=True),
            "is_visible_to_reviewers": SimpleNamespace(),
            "tracks": SimpleNamespace(queryset=None),
            "submission_types": SimpleNamespace(queryset=None),
            "limit_teams": SimpleNamespace(queryset=None),
        }

    monkeypatch.setattr(QuestionOrgaForm.__mro__[1], "__init__", fake_init)


def _make_event(has_active_tracks, sub_type_count):
    return SimpleNamespace(
        has_active_tracks=has_active_tracks,
        tracks=SimpleNamespace(all=lambda: "tracks_qs"),
        submission_types=SimpleNamespace(
            count=lambda: sub_type_count,
            all=lambda: "subtypes_qs",
        ),
        teams=SimpleNamespace(all=lambda: "teams_qs"),
    )


def test_c2_submission_with_tracks_and_subtypes(stub_super_init):
    """Phủ nhánh L448→L450 (Sai), L450→L453 (Sai), L454→L460 (Sai)."""
    event = _make_event(has_active_tracks=True, sub_type_count=1)
    inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "is_visible_to_reviewers" in form.fields
    assert form.fields["tracks"].queryset == "tracks_qs"
    assert form.fields["submission_types"].queryset == "subtypes_qs"
    assert form.fields["limit_teams"].queryset == "teams_qs"


def test_c2_reviewer_pops_all_three(stub_super_init):
    """Phủ nhánh L448→L449 (Đúng), L450→L451 (Đúng), L454→L458 (Đúng)."""
    event = _make_event(has_active_tracks=True, sub_type_count=1)
    inst = SimpleNamespace(target=QuestionTarget.REVIEWER, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "is_visible_to_reviewers" not in form.fields
    assert "tracks" not in form.fields
    assert "submission_types" not in form.fields
    assert form.fields["limit_teams"].queryset == "teams_qs"


def test_c2_submission_without_tracks_and_without_subtypes(stub_super_init):
    """Phủ nhánh phụ `not event.has_active_tracks` (L450→L451) và `not event.submission_types.count()` (L454→L458)."""
    event = _make_event(has_active_tracks=False, sub_type_count=0)
    inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "is_visible_to_reviewers" in form.fields
    assert "tracks" not in form.fields
    assert "submission_types" not in form.fields
```
