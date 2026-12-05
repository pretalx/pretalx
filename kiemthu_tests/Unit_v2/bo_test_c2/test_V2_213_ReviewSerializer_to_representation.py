# V2-213 (ReviewSerializer.to_representation) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.api.serializers.review import ReviewSerializer, ReviewWriteSerializer

pytestmark = pytest.mark.unit


def test_V2_213_C2_branch_L165_true_hides_user(monkeypatch):
    super_mock = MagicMock(return_value={"id": 1, "user": "bob"})
    monkeypatch.setattr(ReviewWriteSerializer, "to_representation", super_mock)

    serializer = ReviewSerializer.__new__(ReviewSerializer)
    serializer._hide_reviewer_identity = True
    instance = SimpleNamespace(pk=1)

    result = serializer.to_representation(instance)

    assert result == {"id": 1}
    assert "user" not in result
    super_mock.assert_called_once_with(instance)


def test_V2_213_C2_branch_L165_false_keeps_user(monkeypatch):
    super_mock = MagicMock(return_value={"id": 2, "user": "bob"})
    monkeypatch.setattr(ReviewWriteSerializer, "to_representation", super_mock)

    serializer = ReviewSerializer.__new__(ReviewSerializer)
    serializer._hide_reviewer_identity = False
    instance = SimpleNamespace(pk=2)

    result = serializer.to_representation(instance)

    assert result == {"id": 2, "user": "bob"}
    super_mock.assert_called_once_with(instance)
