# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-041` (`questions_for_user`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/domain/queries/question.py` (dòng 53–90)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_041_questions_for_user.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 22`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)
- Số ca kiểm thử thực tế: **7 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-041-WB-01 | `START → 1 → 3 → 5 → 6 → 12 → 14 → 15 → EXIT` | L65→L70 (Sai); L70→L73 (Sai); L73→L75 (Đúng); L86→L89 (Sai) |
| P2 | V2-041-WB-02 | `START → 1 → 3 → 5 → 7 → 8 → 12 → 14 → 15 → EXIT` | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L79 (Đúng); L86→L89 (Sai) |
| P3 | V2-041-WB-03 | `START → 1 → 3 → 5 → 7 → 9 → 10 → 12 → 14 → 15 → EXIT` | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L82 (Đúng); L86→L89 (Sai) |
| P4 | V2-041-WB-04 | `START → 1 → 3 → 5 → 7 → 9 → 10 → 12 → 13 → 15 → EXIT` | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L82 (Đúng); L86→L87 (Đúng) |
| P5 | V2-041-WB-05 | `START → 1 → 3 → 5 → 7 → 9 → 11 → EXIT` | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L84 (Sai) |
| P6 | V2-041-WB-06 | `START → 1 → 2 → 12 → 14 → 15 → EXIT` | L65→L66 (Đúng); L86→L89 (Sai) |
| P7 | V2-041-WB-07 | `START → 1 → 3 → 4 → 12 → 14 → 15 → EXIT` | L65→L70 (Sai); L70→L72 (Đúng); L86→L89 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-041-WB-01 | P1 | `test_questions_for_user_branches[False-perms2-False-False-all_objects]` | Tham số (is_anonymous, perms, reviewer, can_names, expected_label) = (False, set(), True, True, 'all_objects'); event, all_qs, default_qs = _make_event(); user = SimpleNamespace(is_anonymous=is_anonymous, has_perm=lambd… | assert result is expected; assert result.selected_related == ('event', 'event__cfp'); assert result.distinct_called is True (+1 assert) | L65→L70 (Sai); L70→L73 (Sai); L73→L75 (Đúng); L86→L89 (Sai) | Pass |
| V2-041-WB-02 | P2 | `test_questions_for_user_branches[False-perms3-False-False-all_objects]` | Tham số (is_anonymous, perms, reviewer, can_names, expected_label) = (False, set(), True, False, 'default'); event, all_qs, default_qs = _make_event(); user = SimpleNamespace(is_anonymous=is_anonymous, has_perm=lambda p… | assert result is expected; assert result.selected_related == ('event', 'event__cfp'); assert result.distinct_called is True (+1 assert) | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L79 (Đúng); L86→L89 (Sai) | Pass |
| V2-041-WB-03 | P3 | `test_questions_for_user_branches[False-perms4-False-False-default]` | Tham số (is_anonymous, perms, reviewer, can_names, expected_label) = (False, {'submission.update_question'}, False, False, 'all_objects'); event, all_qs, default_qs = _make_event(); user = SimpleNamespace(is_anonymous=i… | assert result is expected; assert result.selected_related == ('event', 'event__cfp'); assert result.distinct_called is True (+1 assert) | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L82 (Đúng); L86→L89 (Sai) | Pass |
| V2-041-WB-04 | P4 | `test_questions_for_user_branches[True-perms5-False-False-default]` | Tham số (is_anonymous, perms, reviewer, can_names, expected_label) = (False, {'submission.orga_list_question'}, False, False, 'all_objects'); event, all_qs, default_qs = _make_event(); user = SimpleNamespace(is_anonymou… | assert result is expected; assert result.selected_related == ('event', 'event__cfp'); assert result.distinct_called is True (+1 assert) | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L82 (Đúng); L86→L87 (Đúng) | Pass |
| V2-041-WB-05 | P5 | `test_questions_for_user_returns_none_without_permissions` | event, _, _ = _make_event(); user = SimpleNamespace(is_anonymous=True, has_perm=lambda perm, ev: False) | assert question_queries.questions_for_user(event, user) == 'NONE' | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L84 (Sai) | Pass |
| V2-041-WB-06 | P6 | `test_questions_for_user_branches[False-perms0-True-True-all_objects]` | Tham số (is_anonymous, perms, reviewer, can_names, expected_label) = (False, {'submission.list_question'}, False, False, 'default'); event, all_qs, default_qs = _make_event(); user = SimpleNamespace(is_anonymous=is_anon… | assert result is expected; assert result.selected_related == ('event', 'event__cfp'); assert result.distinct_called is True (+1 assert) | L65→L66 (Đúng); L86→L89 (Sai) | Pass |
| V2-041-WB-07 | P7 | `test_questions_for_user_branches[False-perms1-True-False-default]` | Tham số (is_anonymous, perms, reviewer, can_names, expected_label) = (True, {'submission.list_question'}, False, False, 'default'); event, all_qs, default_qs = _make_event(); user = SimpleNamespace(is_anonymous=is_anony… | assert result is expected; assert result.selected_related == ('event', 'event__cfp'); assert result.distinct_called is True (+1 assert) | L65→L70 (Sai); L70→L72 (Đúng); L86→L89 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_041_questions_for_user.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_041_questions_for_user.py
# U108 (questions_for_user) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db.models import Q
from pretalx.submission.domain.queries import question as question_queries
from pretalx.submission.enums import QuestionTarget


pytestmark = pytest.mark.unit

class _DummyQuery:
    def __init__(self, label):
        self.label = label
        self.filters = []
        self.all_called = False
        self.selected_related = None
        self.distinct_called = False

    def filter(self, *args, **kwargs):
        self.filters.append((args, kwargs))
        return self

    def all(self):
        self.all_called = True
        return self

    def select_related(self, *fields):
        self.selected_related = fields
        return self

    def distinct(self):
        self.distinct_called = True
        return self

def _make_event():
    all_qs = _DummyQuery("all_objects")
    default_qs = _DummyQuery("default")
    default_qs.none = lambda: "NONE"

    def questions(manager=None):
        if manager == "all_objects":
            return all_qs
        raise AssertionError(f"unexpected manager {manager}")

    # `event.questions` is both an attribute (`.filter`, `.none`) and callable (`(manager="all_objects")`)
    class _QuestionsAttr:
        def __call__(self, manager=None):
            return questions(manager=manager)

        def filter(self, *args, **kwargs):
            return default_qs.filter(*args, **kwargs)

        def none(self):
            return default_qs.none()

    return SimpleNamespace(questions=_QuestionsAttr()), all_qs, default_qs

class _AnswerQuery:
    def __init__(self, items):
        self._items = items

    def filter(self, **kwargs):
        return self

    def select_related(self, *fields):
        return self

    def prefetch_related(self, *fields):
        return self._items


@pytest.mark.parametrize(
    ("is_anonymous", "perms", "reviewer", "can_names", "expected_label"),
    (
        (False, set(), True, True, "all_objects"),
        (False, set(), True, False, "default"),
        (False, {"submission.update_question"}, False, False, "all_objects"),
        (False, {"submission.orga_list_question"}, False, False, "all_objects"),
        (False, {"submission.list_question"}, False, False, "default"),
        (True, {"submission.list_question"}, False, False, "default"),
    ),
)
def test_questions_for_user_branches(
    monkeypatch, is_anonymous, perms, reviewer, can_names, expected_label
):
    event, all_qs, default_qs = _make_event()
    monkeypatch.setattr(question_queries, "is_reviewer", lambda u, e: reviewer)
    monkeypatch.setattr(
        question_queries, "can_view_speaker_names", lambda u, e: can_names
    )
    user = SimpleNamespace(
        is_anonymous=is_anonymous,
        has_perm=lambda perm, ev: perm in perms,
        teams=SimpleNamespace(all=lambda: ["team-a"]),
    )

    result = question_queries.questions_for_user(event, user)

    expected = all_qs if expected_label == "all_objects" else default_qs
    assert result is expected
    assert result.selected_related == ("event", "event__cfp")
    assert result.distinct_called is True
    last_args, _ = result.filters[-1]
    assert isinstance(last_args[0], Q)


def test_questions_for_user_returns_none_without_permissions(monkeypatch):
    event, _, _ = _make_event()
    monkeypatch.setattr(question_queries, "is_reviewer", lambda u, e: False)
    user = SimpleNamespace(
        is_anonymous=True,
        has_perm=lambda perm, ev: False,
    )

    assert question_queries.questions_for_user(event, user) == "NONE"
```
