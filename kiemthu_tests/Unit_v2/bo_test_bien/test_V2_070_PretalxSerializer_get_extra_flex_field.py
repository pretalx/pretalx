# V2-070 (PretalxSerializer.get_extra_flex_field) — Bộ test Giá trị biên & Cận biên (BVA)
from types import SimpleNamespace

import pytest

from pretalx.api.serializers.mixins import PretalxSerializer

pytestmark = pytest.mark.unit


def _make_serializer(config):
    return SimpleNamespace(
        extra_flex_field_config=config,
        _extra_flex_field_serializers={},
        Meta=SimpleNamespace(extra_expandable_fields={"answers": ("Lazy", {})}),
        context={},
        _get_serializer_class_from_lazy_string=lambda klass: (
            lambda **kw: SimpleNamespace(kwargs=kw)
        ),
    )


def test_v2_070_bb_05_empty_expand_list_boundary():
    ser = _make_serializer({"expand": ([], {})})
    assert PretalxSerializer.get_extra_flex_field(ser, "answers") is None


def test_v2_070_bb_06_single_expand_item_and_single_config_key():
    ser = _make_serializer({"expand": (["answers"], {})})
    res = PretalxSerializer.get_extra_flex_field(ser, "answers")
    assert res is not None
    assert res.kwargs == {"context": {}, "parent": ser}


def test_v2_070_bb_07_two_config_keys_with_nested_match():
    ser = _make_serializer(
        {
            "expand": (["answers"], {}),
            "fields": ([], {"answers": ["id"]}),
        }
    )
    res = PretalxSerializer.get_extra_flex_field(ser, "answers")
    assert res.kwargs["fields"] == ["id"]
