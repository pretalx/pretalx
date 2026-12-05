from datetime import datetime, timedelta, timezone
from types import SimpleNamespace

from pretalx.submission.domain import cfp as cfp_mod
from pretalx.submission.domain.cfp import cfp_deadlines


TZ_PLUS2 = timezone(timedelta(hours=2))


def test_V2_377_C2_L27_true_with_cfp_deadline(monkeypatch):
    """Phủ nhánh L27->L28 (Đúng): event.cfp.deadline truthy và comprehension lặp >= 1 lần."""
    dt1 = datetime(2026, 5, 1, 10, 0, 0, tzinfo=timezone.utc)
    dt_cfp = datetime(2026, 6, 1, 10, 0, 0, tzinfo=timezone.utc)
    st1 = SimpleNamespace(id=1)
    st2 = SimpleNamespace(id=2)
    event = SimpleNamespace(tz=TZ_PLUS2, cfp=SimpleNamespace(deadline=dt_cfp))
    monkeypatch.setattr(
        cfp_mod, "submission_types_by_deadline", lambda e: {dt1: [st1, st2]}
    )

    result = cfp_deadlines(event)
    assert result == [
        (dt1.astimezone(TZ_PLUS2), st1),
        (dt1.astimezone(TZ_PLUS2), st2),
        (dt_cfp.astimezone(TZ_PLUS2), None),
    ]


def test_V2_377_C2_L27_false_without_cfp_deadline(monkeypatch):
    """Phủ nhánh L27->L29 (Sai): event.cfp.deadline là None và comprehension 0 lần lặp."""
    event = SimpleNamespace(tz=timezone.utc, cfp=SimpleNamespace(deadline=None))
    monkeypatch.setattr(cfp_mod, "submission_types_by_deadline", lambda e: {})

    assert cfp_deadlines(event) == []
