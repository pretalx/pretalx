# V2-213 (ReviewSerializer.to_representation) — Bộ test Phân hoạch
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.api.serializers.review import ReviewSerializer, ReviewWriteSerializer

pytestmark = pytest.mark.unit


def _make_serializer(hide_identity):
    serializer = ReviewSerializer.__new__(ReviewSerializer)
    serializer._hide_reviewer_identity = hide_identity
    return serializer


def test_V2_213_BB_01(monkeypatch):
    monkeypatch.setattr(
        ReviewWriteSerializer,
        "to_representation",
        MagicMock(return_value={"id": 1, "user": "alice", "score": 5}),
    )
    serializer = _make_serializer(hide_identity=True)

    result = serializer.to_representation(SimpleNamespace(pk=1))

    assert result == {"id": 1, "score": 5}


def test_V2_213_BB_02(monkeypatch):
    monkeypatch.setattr(
        ReviewWriteSerializer,
        "to_representation",
        MagicMock(return_value={"id": 1, "score": 5}),
    )
    serializer = _make_serializer(hide_identity=True)

    result = serializer.to_representation(SimpleNamespace(pk=1))

    assert result == {"id": 1, "score": 5}


def test_V2_213_BB_03(monkeypatch):
    monkeypatch.setattr(
        ReviewWriteSerializer,
        "to_representation",
        MagicMock(return_value={"id": 1, "user": "alice", "score": 5}),
    )
    serializer = _make_serializer(hide_identity=False)

    result = serializer.to_representation(SimpleNamespace(pk=1))

    assert result == {"id": 1, "user": "alice", "score": 5}
