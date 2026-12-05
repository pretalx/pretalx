# V2-071 (SubmissionOrgaSerializer.create) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.api.serializers import submission as sub_ser_mod
from pretalx.api.serializers.submission import SubmissionOrgaSerializer

pytestmark = pytest.mark.unit


def _setup(monkeypatch):
    captured = {}
    created_sub = SimpleNamespace(
        assigned_reviewers=SimpleNamespace(set=MagicMock()),
    )

    def fake_submission(**kw):
        captured["submission_kwargs"] = dict(kw)
        return created_sub

    monkeypatch.setattr(sub_ser_mod, "Submission", fake_submission)
    monkeypatch.setattr(
        sub_ser_mod,
        "create_submission",
        lambda *, submission, user, orga, tags: submission,
    )
    ser = SimpleNamespace(
        event=SimpleNamespace(locale="en"),
        context={"request": SimpleNamespace(user=SimpleNamespace(pk=1))},
        _store_image=MagicMock(),
    )
    return ser, created_sub, captured


def test_c2_all_true_branches(monkeypatch):
    # L400->L401 (T), L402->L403 (T), L411->L412 (T), L413->L414 (T)
    ser, created_sub, captured = _setup(monkeypatch)
    img, r1 = object(), object()

    res = SubmissionOrgaSerializer.create(
        ser,
        {
            "title": "Talk",
            "get_duration": 30,
            "assigned_reviewers": [r1],
            "image": img,
        },
    )

    assert res is created_sub
    assert captured["submission_kwargs"]["duration"] == 30
    assert captured["submission_kwargs"]["content_locale"] == "en"
    created_sub.assigned_reviewers.set.assert_called_once_with([r1])
    ser._store_image.assert_called_once_with(created_sub, img)


def test_c2_all_false_branches(monkeypatch):
    # L400->L402 (F), L402->L405 (F), L411->L413 (F), L413->L415 (F)
    ser, created_sub, captured = _setup(monkeypatch)

    res = SubmissionOrgaSerializer.create(
        ser,
        {
            "title": "Talk",
            "content_locale": "fr",
        },
    )

    assert res is created_sub
    assert "duration" not in captured["submission_kwargs"]
    assert captured["submission_kwargs"]["content_locale"] == "fr"
    created_sub.assigned_reviewers.set.assert_not_called()
    ser._store_image.assert_not_called()
