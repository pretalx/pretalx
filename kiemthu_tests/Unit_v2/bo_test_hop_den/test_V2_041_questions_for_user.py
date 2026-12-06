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
