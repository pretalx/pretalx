"""V2-070 (PretalxSerializer.get_extra_flex_field) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: extra_field, self.extra_flex_field_config (nested value[1]), self._extra_flex_field_serializers (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-070 (PretalxSerializer.get_extra_flex_field) — Bộ test Phân hoạch (Equivalence Partitioning)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.api.serializers.mixins import PretalxSerializer

pytestmark = pytest.mark.unit


def _make_serializer(*, config, cached=None, expandable=None, context=None):
    created = []

    def fake_serializer_cls(**kwargs):
        obj = SimpleNamespace(kwargs=kwargs)
        created.append(obj)
        return obj

    lazy_loader = MagicMock(return_value=fake_serializer_cls)
    ser = SimpleNamespace(
        extra_flex_field_config=config,
        _extra_flex_field_serializers={} if cached is None else dict(cached),
        Meta=SimpleNamespace(extra_expandable_fields=expandable or {}),
        context=context if context is not None else {"req": "r"},
        _get_serializer_class_from_lazy_string=lazy_loader,
    )
    return ser, lazy_loader, created


def test_v2_070_bb_01_not_in_expand_returns_none():
    ser, lazy_loader, _ = _make_serializer(config={"expand": (["speakers"], {})})

    assert PretalxSerializer.get_extra_flex_field(ser, "answers") is None
    lazy_loader.assert_not_called()


def test_v2_070_bb_02_already_cached_reused():
    cached_obj = object()
    ser, lazy_loader, _ = _make_serializer(
        config={"expand": (["answers"], {})},
        cached={"answers": cached_obj},
    )

    result = PretalxSerializer.get_extra_flex_field(ser, "answers")

    assert result is cached_obj
    lazy_loader.assert_not_called()


def test_v2_070_bb_03_build_without_nested_config_and_do_not_mutate_meta():
    base_settings = {"many": True}
    ser, lazy_loader, _ = _make_serializer(
        config={"expand": (["answers"], {})},
        expandable={"answers": ("LazyAnswer", base_settings)},
    )

    result = PretalxSerializer.get_extra_flex_field(ser, "answers")

    lazy_loader.assert_called_once_with("LazyAnswer")
    assert result.kwargs == {"many": True, "context": {"req": "r"}, "parent": ser}
    assert base_settings == {"many": True}
    assert ser._extra_flex_field_serializers["answers"] is result


def test_v2_070_bb_04_build_with_matching_and_non_matching_nested_config():
    ser, _, _ = _make_serializer(
        config={
            "expand": (["answers"], {}),
            "fields": ([], {"answers": ["id"]}),
            "omit": ([], {"other": ["x"]}),
        },
        expandable={"answers": ("LazyAnswer", {})},
    )

    result = PretalxSerializer.get_extra_flex_field(ser, "answers")

    assert result.kwargs["fields"] == ["id"]
    assert "omit" not in result.kwargs
