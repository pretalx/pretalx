# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-041` (`questions_for_user`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/domain/queries/question.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_041_questions_for_user.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| User.is_anonymous | P1: True (anonymous); P2: False | — |
| Quyền orga_update_submission | P1: có; P2: không | — |
| Is_reviewer(user,event) | P1: True; P2: False | — |
| Can_view_speaker_names(user,event) (khi restricted_reviewer) | P1: True; P2: False (giai đoạn ẩn danh) | — |
| Quyền update_question / orga_list_question / list_question | P1: có update_question; P2: chỉ orga_list_question; P3: chỉ list_question | P4: không quyền nào |
| Question.limit_teams | P1: rỗng (không giới hạn); P2: chứa team của user; P3: chỉ team khác | — |
| Question.active / is_public / is_visible_to_reviewers / target | P1: kết hợp các cờ | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-041-BB-01` | Phân hoạch | user.is_anonymous: P2; orga_update_submission: P2; is_reviewer: P1; can_view_speaker_names: P1; limit_teams: P1; cờ Question: P1 | user đăng nhập là reviewer, không có orga_update_submission; phase cho xem tên speaker; Q1 active is_visible_to_reviewers=True, Q2 active target=reviewer, Q3 active is_visible_to_reviewers=False, Q4 inactive is_visible_to_reviewers=True; không câu hỏi nào có limit_teams | event, user | Trả về {Q1,Q2}; không có Q3 (ẩn khỏi reviewer), Q4 (inactive) | Đúng như kết quả mong đợi | **Pass** |
| `V2-041-BB-02` | Phân hoạch | user.is_anonymous: P2; orga_update_submission: P2; is_reviewer: P1; can_view_speaker_names: P2 | reviewer không có orga_update_submission; phase ẩn danh (không xem tên); Q1 is_public=True, Q2 is_public=False is_visible_to_reviewers=True | event, user | Trả về {Q1} (chỉ câu hỏi public, manager mặc định chỉ active) | Đúng như kết quả mong đợi | **Pass** |
| `V2-041-BB-03` | Phân hoạch | user.is_anonymous: P2; orga_update_submission: P1; is_reviewer: P1; quyền: P1; limit_teams: P2 | user vừa là reviewer vừa có orga_update_submission và update_question, thuộc team T1; Q1 active is_visible_to_reviewers=False limit_teams={T1}; Q2 inactive không limit | event, user | Không bị coi restricted_reviewer; nhánh update_question (all_objects): trả về {Q1,Q2}; không trùng lặp (distinct) | Đúng như kết quả mong đợi | **Pass** |
| `V2-041-BB-04` | Phân hoạch | user.is_anonymous: P2; orga_update_submission: P2; is_reviewer: P2; quyền: P2; limit_teams: P3 | team member chỉ có orga_list_question, thuộc team T1, không phải reviewer; Q1 active limit_teams={T2}; Q2 inactive không limit | event, user | Trả về {Q2} (thấy cả câu hỏi inactive); Q1 bị loại do limit_teams chỉ gồm team khác | Đúng như kết quả mong đợi | **Pass** |
| `V2-041-BB-05` | Phân hoạch | user.is_anonymous: P1; quyền: P3 | AnonymousUser; event public (có list_question); Q1 public, Q2 không public, Q3 public limit_teams={T1} | event, AnonymousUser | Trả về {Q1}; Q2 bị loại (không public); Q3 bị loại do team_filter limit_teams__isnull=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-041-BB-06` | Phân hoạch | quyền: P4 | user đăng nhập không quyền nào (event chưa public) | event, user | Trả về queryset rỗng event.questions.none() | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_041_questions_for_user.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_041_questions_for_user.py
"""V2-041 (questions_for_user) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): user.is_anonymous, quyền orga_update_submission, is_reviewer(user,event), can_view_speaker_names(user,event) (khi restricted_reviewer), quyền update_question / orga_list_question / list_question, Question.limit_teams, Question.active / is_public / is_visible_to_reviewers / target
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from django.contrib.auth.models import AnonymousUser
from django.db.models import Q

from pretalx.submission.domain.queries import question as question_queries
from pretalx.submission.domain.queries.question import questions_for_user


class _FakeQuestion:
    def __init__(
        self,
        *,
        active=True,
        is_public=False,
        is_visible_to_reviewers=False,
        target="submission",
        limit_teams=(),
    ):
        self.active = active
        self.is_public = is_public
        self.is_visible_to_reviewers = is_visible_to_reviewers
        self.target = target
        self.limit_teams = set(limit_teams)


def _matches_lookup(item, key, value):
    if key == "limit_teams__isnull":
        return (len(item.limit_teams) == 0) is bool(value)
    if key == "limit_teams__in":
        return bool(item.limit_teams & set(value))
    return getattr(item, key) == value


def _matches_q(item, q_obj):
    results = []
    for child in q_obj.children:
        if isinstance(child, Q):
            results.append(_matches_q(item, child))
        else:
            key, value = child
            results.append(_matches_lookup(item, key, value))
    matched = all(results) if q_obj.connector == Q.AND else any(results)
    return not matched if q_obj.negated else matched


class _FakeQuestionQuerySet:
    def __init__(self, items):
        self._items = list(items)

    def filter(self, *args, **kwargs):
        filtered = []
        for item in self._items:
            ok_q = all(_matches_q(item, q_obj) for q_obj in args)
            ok_kw = all(_matches_lookup(item, k, v) for k, v in kwargs.items())
            if ok_q and ok_kw:
                filtered.append(item)
        return _FakeQuestionQuerySet(filtered)

    def all(self):
        return self

    def select_related(self, *fields):
        return self

    def distinct(self):
        seen = []
        for item in self._items:
            if item not in seen:
                seen.append(item)
        return _FakeQuestionQuerySet(seen)

    def __iter__(self):
        return iter(self._items)


def _make_event(questions):
    all_items = list(questions)
    active_items = [q for q in all_items if q.active]

    class _QuestionsAttr:
        def __call__(self, manager=None):
            if manager == "all_objects":
                return _FakeQuestionQuerySet(all_items)
            return _FakeQuestionQuerySet(active_items)

        def filter(self, *args, **kwargs):
            return _FakeQuestionQuerySet(active_items).filter(*args, **kwargs)

        def none(self):
            return _FakeQuestionQuerySet([])

    return SimpleNamespace(questions=_QuestionsAttr())


def _make_user(*, perms=(), teams=()):
    perm_set = set(perms)
    team_list = list(teams)
    return SimpleNamespace(
        is_anonymous=False,
        has_perm=lambda perm, ev: perm in perm_set,
        teams=SimpleNamespace(all=lambda: team_list),
    )


def _result(event, user):
    return set(questions_for_user(event, user))


def test_V2_041_BB_01(monkeypatch):
    q1 = _FakeQuestion(is_visible_to_reviewers=True)
    q2 = _FakeQuestion(target="reviewer")
    q3 = _FakeQuestion(is_visible_to_reviewers=False)
    q4 = _FakeQuestion(active=False, is_visible_to_reviewers=True)
    event = _make_event([q1, q2, q3, q4])
    user = _make_user()
    monkeypatch.setattr(question_queries, "is_reviewer", lambda u, e: True)
    monkeypatch.setattr(question_queries, "can_view_speaker_names", lambda u, e: True)
    assert _result(event, user) == {q1, q2}


def test_V2_041_BB_02(monkeypatch):
    q1 = _FakeQuestion(is_public=True)
    q2 = _FakeQuestion(is_public=False, is_visible_to_reviewers=True)
    event = _make_event([q1, q2])
    user = _make_user()
    monkeypatch.setattr(question_queries, "is_reviewer", lambda u, e: True)
    monkeypatch.setattr(question_queries, "can_view_speaker_names", lambda u, e: False)
    assert _result(event, user) == {q1}


def test_V2_041_BB_03(monkeypatch):
    t1 = "team-1"
    q1 = _FakeQuestion(is_visible_to_reviewers=False, limit_teams={t1})
    q2 = _FakeQuestion(active=False)
    event = _make_event([q1, q2])
    user = _make_user(
        perms={"submission.orga_update_submission", "submission.update_question"},
        teams=[t1],
    )
    monkeypatch.setattr(question_queries, "is_reviewer", lambda u, e: True)
    result = list(questions_for_user(event, user))
    assert set(result) == {q1, q2} and len(result) == 2


def test_V2_041_BB_04(monkeypatch):
    t1, t2 = "team-1", "team-2"
    q1 = _FakeQuestion(limit_teams={t2})
    q2 = _FakeQuestion(active=False)
    event = _make_event([q1, q2])
    user = _make_user(perms={"submission.orga_list_question"}, teams=[t1])
    monkeypatch.setattr(question_queries, "is_reviewer", lambda u, e: False)
    assert _result(event, user) == {q2}


def test_V2_041_BB_05(monkeypatch):
    t1 = "team-1"
    q1 = _FakeQuestion(is_public=True)
    q2 = _FakeQuestion(is_public=False)
    q3 = _FakeQuestion(is_public=True, limit_teams={t1})
    event = _make_event([q1, q2, q3])
    anon = AnonymousUser()
    monkeypatch.setattr(anon, "has_perm", lambda perm, ev: perm == "submission.list_question")
    monkeypatch.setattr(question_queries, "is_reviewer", lambda u, e: False)
    assert _result(event, anon) == {q1}


def test_V2_041_BB_06(monkeypatch):
    q1 = _FakeQuestion(is_public=True)
    event = _make_event([q1])
    user = _make_user()
    monkeypatch.setattr(question_queries, "is_reviewer", lambda u, e: False)
    assert _result(event, user) == set()
```
