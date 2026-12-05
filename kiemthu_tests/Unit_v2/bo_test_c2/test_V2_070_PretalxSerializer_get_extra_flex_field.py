# V2-070 (PretalxSerializer.get_extra_flex_field) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.api.serializers.mixins import PretalxSerializer

pytestmark = pytest.mark.unit


def _make_serializer(*, config, cached=None):
    return SimpleNamespace(
        extra_flex_field_config=config,
        _extra_flex_field_serializers={} if cached is None else dict(cached),
        Meta=SimpleNamespace(extra_expandable_fields={"answers": ("Lazy", {})}),
        context={"c": 1},
        _get_serializer_class_from_lazy_string=lambda klass: (
            lambda **kw: SimpleNamespace(kwargs=kw)
        ),
    )


def test_c2_not_in_expand_returns_none():
    # L140->L141 (T)
    ser = _make_serializer(config={"expand": ([], {})})
    assert PretalxSerializer.get_extra_flex_field(ser, "answers") is None


def test_c2_cached_serializer_returned():
    # L140->L143 (F), L143->L155 (F)
    cached_obj = object()
    ser = _make_serializer(
        config={"expand": (["answers"], {})},
        cached={"answers": cached_obj},
    )
    assert PretalxSerializer.get_extra_flex_field(ser, "answers") is cached_obj


def test_c2_build_serializer_covers_loop_and_both_inner_branches():
    # L140->L143 (F), L143->L144 (T), L149 loop (3x) + exit, L150 (T & F)
    ser = _make_serializer(
        config={
            "expand": (["answers"], {}),
            "fields": ([], {"answers": ["id"]}),
            "omit": ([], {"other": ["x"]}),
        }
    )
    res = PretalxSerializer.get_extra_flex_field(ser, "answers")
    assert res.kwargs == {"context": {"c": 1}, "parent": ser, "fields": ["id"]}
    assert ser._extra_flex_field_serializers["answers"] is res
