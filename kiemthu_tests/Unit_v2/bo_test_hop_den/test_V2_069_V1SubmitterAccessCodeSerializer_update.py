"""V2-069 (V1SubmitterAccessCodeSerializer.update) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): validated_data["track"], khóa 'track' trong self.initial_data, validated_data["submission_type"], khóa 'submission_type' trong self.initial_data
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
