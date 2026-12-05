# V2-219 (ReviewViewSet.get_unversioned_serializer_class) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.api.serializers.review import ReviewSerializer, ReviewWriteSerializer
from pretalx.api.views.review import ReviewViewSet

pytestmark = pytest.mark.unit


def test_V2_219_C2_branch_L97_true_unsafe_method_returns_write_serializer():
    view = SimpleNamespace(request=SimpleNamespace(method="POST"))

    cls = ReviewViewSet.get_unversioned_serializer_class(view)

    assert cls is ReviewWriteSerializer


def test_V2_219_C2_branch_L97_false_safe_method_returns_read_serializer():
    view = SimpleNamespace(request=SimpleNamespace(method="GET"))

    cls = ReviewViewSet.get_unversioned_serializer_class(view)

    assert cls is ReviewSerializer
