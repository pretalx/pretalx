from contextlib import contextmanager
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.domain import review as review_mod
from pretalx.submission.domain.review import delete_review


def _patch_atomic(monkeypatch):
    entered = []

    @contextmanager
    def fake_atomic():
        entered.append("enter")
        yield
        entered.append("exit")

    monkeypatch.setattr(review_mod.transaction, "atomic", fake_atomic)
    return entered


def test_V2_382_C2_L27_loop_zero_times(monkeypatch):
    """Phủ nhánh L27->L29 (thoát vòng lặp ngay): review không có câu trả lời."""
    entered = _patch_atomic(monkeypatch)
    review = SimpleNamespace(
        answers=SimpleNamespace(all=MagicMock(return_value=[])),
        delete=MagicMock(),
    )

    assert delete_review(review, person=None) is None
    assert entered == ["enter", "exit"]
    review.delete.assert_called_once_with(log_kwargs={"person": None, "orga": True})


def test_V2_382_C2_L27_loop_multiple_times(monkeypatch):
    """Phủ nhánh L27->L28 (lặp) và L27->L29 (thoát vòng lặp): review có 2 câu trả lời."""
    entered = _patch_atomic(monkeypatch)
    a1 = SimpleNamespace(delete=MagicMock())
    a2 = SimpleNamespace(delete=MagicMock())
    person = SimpleNamespace(id=7)
    review = SimpleNamespace(
        answers=SimpleNamespace(all=MagicMock(return_value=[a1, a2])),
        delete=MagicMock(),
    )

    assert delete_review(review, person=person) is None
    assert entered == ["enter", "exit"]
    a1.delete.assert_called_once_with(skip_log=True)
    a2.delete.assert_called_once_with(skip_log=True)
    review.delete.assert_called_once_with(log_kwargs={"person": person, "orga": True})
