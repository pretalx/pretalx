"""V2-117 (ReviewAssignmentForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): reviewers, đội reviewer của event
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): review_mapping, submissions, event
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.orga.forms.review import ReviewAssignmentForm


class _StubObj(SimpleNamespace):
    __hash__ = object.__hash__
    __eq__ = object.__eq__


class _DummyQuerySet:
    def __init__(self, items=None):
        self._items = list(items or [])

    def filter(self, **kwargs):
        return self

    def order_by(self, field):
        return _DummyQuerySet(sorted(self._items, key=lambda item: getattr(item, field)))

    def prefetch_related(self, *fields):
        return self

    def select_related(self, *fields):
        return self

    def exists(self):
        return bool(self._items)

    def all(self):
        return list(self._items)

    def __iter__(self):
        return iter(self._items)


def _make_event(*, reviewers=(), submissions=(), teams=()):
    return _StubObj(
        reviewers=_DummyQuerySet(reviewers),
        submissions=_DummyQuerySet(submissions),
        teams=_DummyQuerySet(teams),
    )


def _make_team(*, members=(), limit_tracks=()):
    return _StubObj(
        members=_DummyQuerySet(members),
        limit_tracks=_DummyQuerySet(limit_tracks),
    )


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_V2_117_BB_01():
    t1, t2 = _StubObj(name="T1"), _StubObj(name="T2")
    u2 = _StubObj(name="Bob")
    u1 = _StubObj(name="Alice")
    subs = [_StubObj(title=title) for title in ("Zeta", "Alpha", "Beta")]
    team = _make_team(members=[u1, u2], limit_tracks=[t1, t2])
    event = _make_event(reviewers=[u2, u1], submissions=subs, teams=[team])
    form = ReviewAssignmentForm(event=event, review_mapping={"u1": ["S1"]})
    assert form.review_mapping == {"u1": ["S1"]}
    assert list(form.reviewers) == [u1, u2]
    assert [s.title for s in form.submissions] == ["Alpha", "Beta", "Zeta"]
    assert form.reviewers_by_track[t1] == {u1, u2}
    assert form.reviewers_by_track[t2] == {u1, u2}
    assert None not in form.reviewers_by_track


def test_V2_117_BB_02():
    u3 = _StubObj(name="U3")
    sub_beta = _StubObj(title="Beta")
    sub_other = _StubObj(title="Other")
    team = _make_team(members=[u3], limit_tracks=[])
    event = _make_event(reviewers=[u3], submissions=[sub_beta, sub_other], teams=[team])
    form = ReviewAssignmentForm(
        event=event,
        review_mapping=None,
        reviewers=_DummyQuerySet([u3]),
        submissions=_DummyQuerySet([sub_beta]),
    )
    assert form.review_mapping == {}
    assert list(form.reviewers) == [u3]
    assert [s.title for s in form.submissions] == ["Beta"]
    assert form.reviewers_by_track[None] == {u3}


def test_V2_117_BB_03():
    event = _make_event()
    form = ReviewAssignmentForm(event=event)
    assert len(form.reviewers_by_track) == 0


# NGHI LỖI: event=None không được kiểm tra, ném AttributeError thay vì lỗi rõ ràng
def test_V2_117_BB_04():
    with pytest.raises((ValueError, TypeError)):
        ReviewAssignmentForm(
            event=None, reviewers=_DummyQuerySet(), submissions=_DummyQuerySet()
        )


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_117_BB_05():
    u1, u2 = _StubObj(name="U1"), _StubObj(name="U2")
    event = _make_event(
        reviewers=[u1, u2],
        teams=[_make_team(members=[u1]), _make_team(members=[u2])],
    )
    form = ReviewAssignmentForm(event=event, reviewers=_DummyQuerySet())
    assert list(form.reviewers) == []


def test_V2_117_BB_06():
    u1, u2 = _StubObj(name="U1"), _StubObj(name="U2")
    event = _make_event(
        reviewers=[u1, u2],
        teams=[_make_team(members=[u1]), _make_team(members=[u2])],
    )
    form = ReviewAssignmentForm(event=event, reviewers=_DummyQuerySet([u1]))
    assert list(form.reviewers) == [u1]


def test_V2_117_BB_07():
    t1 = _StubObj(name="T1")
    u1, u2 = _StubObj(name="U1"), _StubObj(name="U2")
    event = _make_event(
        reviewers=[u1, u2],
        teams=[
            _make_team(members=[u1], limit_tracks=[t1]),
            _make_team(members=[u2], limit_tracks=[t1]),
        ],
    )
    form = ReviewAssignmentForm(event=event)
    assert form.reviewers_by_track[t1] == {u1, u2}


def test_V2_117_BB_08():
    u1 = _StubObj(name="Alice")
    u2 = _StubObj(name="Bob")
    u3 = _StubObj(name="Charlie")
    event = _make_event(
        reviewers=[u1, u2, u3],
        teams=[_make_team(members=[u1]), _make_team(members=[u2]), _make_team(members=[u3])],
    )
    qs = _DummyQuerySet([u2, u1]).order_by("name")
    form = ReviewAssignmentForm(event=event, reviewers=qs)
    assert list(form.reviewers) == [u1, u2]


def test_V2_117_BB_09():
    event = _make_event()
    form = ReviewAssignmentForm(event=event)
    assert len(form.reviewers_by_track) == 0


def test_V2_117_BB_10():
    t1 = _StubObj(name="T1")
    u1 = _StubObj(name="U1")
    event = _make_event(
        reviewers=[u1],
        teams=[_make_team(members=[u1], limit_tracks=[t1])],
    )
    form = ReviewAssignmentForm(event=event)
    assert form.reviewers_by_track[t1] == {u1}
