"""V2-069 (V1SubmitterAccessCodeSerializer.update) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: validated_data["track"] & self.initial_data, validated_data["submission_type"] & self.initial_data (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-069 (V1SubmitterAccessCodeSerializer.update) — Bộ test Phân hoạch (Equivalence Partitioning)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.api.serializers.access_code import V1SubmitterAccessCodeSerializer
from pretalx.api.serializers.mixins import PretalxSerializer

pytestmark = pytest.mark.unit


def _setup(monkeypatch, *, initial_data):
    captured = {}

    def fake_super_update(self, instance, validated_data):
        captured["validated_data"] = dict(validated_data)
        return instance

    monkeypatch.setattr(PretalxSerializer, "update", fake_super_update, raising=False)
    ser = object.__new__(V1SubmitterAccessCodeSerializer)
    ser.initial_data = initial_data
    instance = SimpleNamespace(
        tracks=SimpleNamespace(set=MagicMock(), clear=MagicMock()),
        submission_types=SimpleNamespace(set=MagicMock(), clear=MagicMock()),
    )
    return ser, instance, captured


def test_v2_069_bb_01_set_both_track_and_submission_type(monkeypatch):
    t1, st1 = object(), object()
    ser, instance, captured = _setup(
        monkeypatch, initial_data={"track": 1, "submission_type": 2}
    )

    result = ser.update(
        instance, {"track": t1, "submission_type": st1, "code": "ABC"}
    )

    assert result is instance
    assert captured["validated_data"] == {"code": "ABC"}
    instance.tracks.set.assert_called_once_with([t1])
    instance.tracks.clear.assert_not_called()
    instance.submission_types.set.assert_called_once_with([st1])
    instance.submission_types.clear.assert_not_called()


def test_v2_069_bb_02_clear_both_when_none_in_initial_data(monkeypatch):
    ser, instance, _ = _setup(
        monkeypatch, initial_data={"track": None, "submission_type": None}
    )

    result = ser.update(instance, {"track": None, "submission_type": None})

    assert result is instance
    instance.tracks.clear.assert_called_once_with()
    instance.tracks.set.assert_not_called()
    instance.submission_types.clear.assert_called_once_with()
    instance.submission_types.set.assert_not_called()


def test_v2_069_bb_03_leave_both_untouched_when_omitted(monkeypatch):
    ser, instance, captured = _setup(monkeypatch, initial_data={"code": "XYZ"})

    result = ser.update(instance, {"code": "XYZ"})

    assert result is instance
    assert captured["validated_data"] == {"code": "XYZ"}
    instance.tracks.set.assert_not_called()
    instance.tracks.clear.assert_not_called()
    instance.submission_types.set.assert_not_called()
    instance.submission_types.clear.assert_not_called()


def test_v2_069_bb_04_set_track_and_clear_submission_type(monkeypatch):
    t1 = object()
    ser, instance, _ = _setup(
        monkeypatch, initial_data={"track": 1, "submission_type": None}
    )

    result = ser.update(instance, {"track": t1, "submission_type": None})

    assert result is instance
    instance.tracks.set.assert_called_once_with([t1])
    instance.submission_types.clear.assert_called_once_with()
