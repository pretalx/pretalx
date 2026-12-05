"""V2-071 (SubmissionOrgaSerializer.create) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: validated_data["assigned_reviewers"], validated_data["tags"] (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-071 (SubmissionOrgaSerializer.create) — Bộ test Giá trị biên & Cận biên (BVA)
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
    monkeypatch.setattr(sub_ser_mod, "Submission", lambda **kw: created_sub)

    def fake_create_submission(*, submission, user, orga, tags):
        captured["tags"] = tags
        return submission

    monkeypatch.setattr(sub_ser_mod, "create_submission", fake_create_submission)
    ser = SimpleNamespace(
        event=SimpleNamespace(locale="en"),
        context={"request": SimpleNamespace(user=SimpleNamespace(pk=1))},
        _store_image=MagicMock(),
    )
    return ser, created_sub, captured


def test_v2_071_bb_04_empty_reviewers_and_empty_tags_boundary(monkeypatch):
    ser, created_sub, captured = _setup(monkeypatch)

    SubmissionOrgaSerializer.create(
        ser, {"title": "Talk", "assigned_reviewers": [], "tags": []}
    )

    created_sub.assigned_reviewers.set.assert_called_once_with([])
    assert captured["tags"] == ()


def test_v2_071_bb_05_single_reviewer_and_single_tag_near_boundary(monkeypatch):
    ser, created_sub, captured = _setup(monkeypatch)
    r1, t1 = object(), object()

    SubmissionOrgaSerializer.create(
        ser, {"title": "Talk", "assigned_reviewers": [r1], "tags": [t1]}
    )

    created_sub.assigned_reviewers.set.assert_called_once_with([r1])
    assert captured["tags"] == [t1]
