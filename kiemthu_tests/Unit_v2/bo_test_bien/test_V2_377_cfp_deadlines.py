from datetime import datetime, timezone
from types import SimpleNamespace

from pretalx.submission.domain import cfp as cfp_mod
from pretalx.submission.domain.cfp import cfp_deadlines


def _make_event(deadline=None, tz=timezone.utc):
    return SimpleNamespace(tz=tz, cfp=SimpleNamespace(deadline=deadline))


def test_V2_377_BB_05_zero_submission_type_deadlines(monkeypatch):
    event = _make_event(deadline=None, tz=timezone.utc)
    monkeypatch.setattr(cfp_mod, "submission_types_by_deadline", lambda e: {})
    assert cfp_deadlines(event) == []


def test_V2_377_BB_06_one_submission_type_deadline(monkeypatch):
    dt1 = datetime(2026, 5, 1, 0, 0, 0, tzinfo=timezone.utc)
    st1 = SimpleNamespace(name="Talk")
    event = _make_event(deadline=None, tz=timezone.utc)
    monkeypatch.setattr(cfp_mod, "submission_types_by_deadline", lambda e: {dt1: [st1]})
    assert cfp_deadlines(event) == [(dt1, st1)]


def test_V2_377_BB_07_two_submission_type_deadlines(monkeypatch):
    dt1 = datetime(2026, 5, 1, 0, 0, 0, tzinfo=timezone.utc)
    dt2 = datetime(2026, 5, 2, 0, 0, 0, tzinfo=timezone.utc)
    st1 = SimpleNamespace(name="Talk")
    st2 = SimpleNamespace(name="Lightning")
    event = _make_event(deadline=None, tz=timezone.utc)
    monkeypatch.setattr(
        cfp_mod,
        "submission_types_by_deadline",
        lambda e: {dt1: [st1], dt2: [st2]},
    )
    assert cfp_deadlines(event) == [(dt1, st1), (dt2, st2)]
