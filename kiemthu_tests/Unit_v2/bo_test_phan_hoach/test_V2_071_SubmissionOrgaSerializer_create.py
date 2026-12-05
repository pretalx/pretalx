"""V2-071 (SubmissionOrgaSerializer.create) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: validated_data["assigned_reviewers"], validated_data["tags"], validated_data["get_duration"], validated_data["content_locale"], validated_data["image"] (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-071 (SubmissionOrgaSerializer.create) — Bộ test Phân hoạch (Equivalence Partitioning)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.api.serializers import submission as sub_ser_mod
from pretalx.api.serializers.submission import SubmissionOrgaSerializer

pytestmark = pytest.mark.unit


def _setup(monkeypatch, *, locale="en"):
    captured = {}
    created_sub = SimpleNamespace(
        assigned_reviewers=SimpleNamespace(set=MagicMock()),
    )

    def fake_submission(**kwargs):
        captured["submission_kwargs"] = dict(kwargs)
        return created_sub

    def fake_create_submission(*, submission, user, orga, tags):
        captured["create_call"] = {
            "submission": submission,
            "user": user,
            "orga": orga,
            "tags": tags,
        }
        return submission

    monkeypatch.setattr(sub_ser_mod, "Submission", fake_submission)
    monkeypatch.setattr(sub_ser_mod, "create_submission", fake_create_submission)

    user = SimpleNamespace(pk=1)
    ser = SimpleNamespace(
        event=SimpleNamespace(locale=locale),
        context={"request": SimpleNamespace(user=user)},
        _store_image=MagicMock(),
    )
    return ser, created_sub, user, captured


def test_v2_071_bb_01_all_optional_fields_provided(monkeypatch):
    ser, created_sub, user, captured = _setup(monkeypatch, locale="en")
    t1, r1, img = object(), object(), object()

    result = SubmissionOrgaSerializer.create(
        ser,
        {
            "title": "Talk",
            "get_duration": 45,
            "content_locale": "vi",
            "tags": [t1],
            "assigned_reviewers": [r1],
            "image": img,
        },
    )

    assert result is created_sub
    assert captured["submission_kwargs"] == {
        "title": "Talk",
        "duration": 45,
        "content_locale": "vi",
    }
    assert captured["create_call"] == {
        "submission": created_sub,
        "user": user,
        "orga": True,
        "tags": [t1],
    }
    created_sub.assigned_reviewers.set.assert_called_once_with([r1])
    ser._store_image.assert_called_once_with(created_sub, img)


def test_v2_071_bb_02_minimal_validated_data_uses_defaults(monkeypatch):
    ser, created_sub, user, captured = _setup(monkeypatch, locale="en")

    result = SubmissionOrgaSerializer.create(ser, {"title": "Talk"})

    assert result is created_sub
    assert captured["submission_kwargs"] == {"title": "Talk", "content_locale": "en"}
    assert captured["create_call"]["tags"] == ()
    assert captured["create_call"]["user"] is user
    created_sub.assigned_reviewers.set.assert_not_called()
    ser._store_image.assert_not_called()


def test_v2_071_bb_03_empty_content_locale_and_falsy_image(monkeypatch):
    ser, created_sub, _, captured = _setup(monkeypatch, locale="de")

    result = SubmissionOrgaSerializer.create(
        ser, {"title": "Talk", "content_locale": "", "image": ""}
    )

    assert result is created_sub
    assert captured["submission_kwargs"]["content_locale"] == "de"
    ser._store_image.assert_not_called()
