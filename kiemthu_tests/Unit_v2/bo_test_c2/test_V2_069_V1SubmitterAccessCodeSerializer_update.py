# V2-069 (V1SubmitterAccessCodeSerializer.update) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.api.serializers.access_code import V1SubmitterAccessCodeSerializer
from pretalx.api.serializers.mixins import PretalxSerializer

pytestmark = pytest.mark.unit


def _setup(monkeypatch, *, initial_data):
    monkeypatch.setattr(
        PretalxSerializer,
        "update",
        lambda self, instance, validated_data: instance,
        raising=False,
    )
    ser = object.__new__(V1SubmitterAccessCodeSerializer)
    ser.initial_data = initial_data
    instance = SimpleNamespace(
        tracks=SimpleNamespace(set=MagicMock(), clear=MagicMock()),
        submission_types=SimpleNamespace(set=MagicMock(), clear=MagicMock()),
    )
    return ser, instance


def test_c2_set_track_and_set_submission_type(monkeypatch):
    # L136->L137 (T), L140->L141 (T)
    t1, st1 = object(), object()
    ser, instance = _setup(monkeypatch, initial_data={})

    res = ser.update(instance, {"track": t1, "submission_type": st1})

    assert res is instance
    instance.tracks.set.assert_called_once_with([t1])
    instance.submission_types.set.assert_called_once_with([st1])


def test_c2_clear_track_and_clear_submission_type(monkeypatch):
    # L136->L138 (F), L138->L139 (T), L140->L142 (F), L142->L143 (T)
    ser, instance = _setup(
        monkeypatch, initial_data={"track": None, "submission_type": None}
    )

    res = ser.update(instance, {})

    assert res is instance
    instance.tracks.clear.assert_called_once_with()
    instance.submission_types.clear.assert_called_once_with()


def test_c2_skip_both_when_absent_from_initial_data(monkeypatch):
    # L136->L138 (F), L138->L140 (F), L140->L142 (F), L142->L144 (F)
    ser, instance = _setup(monkeypatch, initial_data={})

    res = ser.update(instance, {})

    assert res is instance
    instance.tracks.set.assert_not_called()
    instance.tracks.clear.assert_not_called()
    instance.submission_types.set.assert_not_called()
    instance.submission_types.clear.assert_not_called()
