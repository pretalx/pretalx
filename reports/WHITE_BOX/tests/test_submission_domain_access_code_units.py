from types import SimpleNamespace

import pytest
from django.db import transaction

from pretalx.common.exceptions import SubmissionError
from pretalx.submission.domain import access_code as access_code_domain

pytestmark = pytest.mark.unit


def _patch_access_code_objects(monkeypatch, *, locked_result):
    calls = {"filter_kwargs": None, "update_kwargs": None}

    class _Query:
        def select_for_update(self):
            return self

        def filter(self, **kwargs):
            calls["filter_kwargs"] = kwargs
            return self

        def first(self):
            return locked_result

        def update(self, **kwargs):
            calls["update_kwargs"] = kwargs
            return 1

    monkeypatch.setattr(
        access_code_domain,
        "SubmitterAccessCode",
        SimpleNamespace(objects=_Query()),
    )
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(
        transaction.Atomic, "__exit__", lambda self, exc_type, exc_val, exc_tb: None
    )
    return calls


def test_redeem_access_code_raises_when_locked_missing(monkeypatch):
    _patch_access_code_objects(monkeypatch, locked_result=None)
    code = SimpleNamespace(pk=7, refresh_from_db=lambda **kwargs: None)

    with pytest.raises(SubmissionError):
        access_code_domain.redeem_access_code(code)


def test_redeem_access_code_raises_when_redemptions_invalid(monkeypatch):
    _patch_access_code_objects(
        monkeypatch,
        locked_result=SimpleNamespace(redemptions_valid=False),
    )
    code = SimpleNamespace(pk=7, refresh_from_db=lambda **kwargs: None)

    with pytest.raises(SubmissionError):
        access_code_domain.redeem_access_code(code)


def test_redeem_access_code_increments_and_refreshes_when_valid(monkeypatch):
    calls = _patch_access_code_objects(
        monkeypatch,
        locked_result=SimpleNamespace(redemptions_valid=True),
    )
    refreshed = []
    code = SimpleNamespace(
        pk=7,
        refresh_from_db=lambda **kwargs: refreshed.append(kwargs),
    )

    access_code_domain.redeem_access_code(code)

    assert calls["filter_kwargs"] == {"pk": 7}
    assert "redeemed" in calls["update_kwargs"]
    assert refreshed == [{"fields": ["redeemed"]}]
