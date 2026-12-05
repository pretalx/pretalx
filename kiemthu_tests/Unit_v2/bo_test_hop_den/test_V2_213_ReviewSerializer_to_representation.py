"""V2-213 (ReviewSerializer.to_representation) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self._hide_reviewer_identity, instance
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
