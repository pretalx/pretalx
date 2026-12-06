"""V2-070 (PretalxSerializer.get_extra_flex_field) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Số phần tử trong danh sách expand, Số khóa cấu hình bổ sung ngoài 'expand'
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Tên trường mở rộng (extra_field), Bộ nhớ đệm serializer (_extra_flex_field_serializers), Cấu hình con cho extra_field (value[1])
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.api.serializers.mixins import PretalxSerializer

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_serializer_bva(config):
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
    ser = _make_serializer_bva({"expand": ([], {})})
    assert PretalxSerializer.get_extra_flex_field(ser, "answers") is None

def test_v2_070_bb_06_single_expand_item_and_single_config_key():
    ser = _make_serializer_bva({"expand": (["answers"], {})})
    res = PretalxSerializer.get_extra_flex_field(ser, "answers")
    assert res is not None
    assert res.kwargs == {"context": {}, "parent": ser}

def test_v2_070_bb_07_two_config_keys_with_nested_match():
    ser = _make_serializer_bva(
        {
            "expand": (["answers"], {}),
            "fields": ([], {"answers": ["id"]}),
        }
    )
    res = PretalxSerializer.get_extra_flex_field(ser, "answers")
    assert res.kwargs["fields"] == ["id"]
