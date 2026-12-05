"""V2-219 (ReviewViewSet.get_unversioned_serializer_class) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.request.method` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-219 (ReviewViewSet.get_unversioned_serializer_class) — Bộ test Phân hoạch
from types import SimpleNamespace

import pytest

from pretalx.api.serializers.review import ReviewSerializer, ReviewWriteSerializer
from pretalx.api.views.review import ReviewViewSet

pytestmark = pytest.mark.unit


def _call_with_method(method):
    view = SimpleNamespace(request=SimpleNamespace(method=method))
    return ReviewViewSet.get_unversioned_serializer_class(view)


def test_V2_219_BB_01():
    assert _call_with_method("GET") is ReviewSerializer


def test_V2_219_BB_02():
    assert _call_with_method("OPTIONS") is ReviewSerializer


def test_V2_219_BB_03():
    assert _call_with_method("POST") is ReviewWriteSerializer


def test_V2_219_BB_04():
    assert _call_with_method("PATCH") is ReviewWriteSerializer
