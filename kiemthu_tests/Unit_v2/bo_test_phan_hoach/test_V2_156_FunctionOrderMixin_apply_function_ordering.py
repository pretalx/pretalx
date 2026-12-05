"""V2-156 (FunctionOrderMixin.apply_function_ordering) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.order_function_lookup`, `descending`, `queryset` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace

from pretalx.common.tables.columns import FunctionOrderMixin


class _FakeQuerySet:
    def __init__(self, annotations=None):
        self.annotations = list(annotations or [])

    def annotate(self, **kwargs):
        return _FakeQuerySet([*self.annotations, kwargs])


def test_v2_156_bb_01_empty_lookup():
    obj = SimpleNamespace(order_function_lookup={})
    qs = _FakeQuerySet()
    result_qs, keys = FunctionOrderMixin.apply_function_ordering(obj, qs, False)
    assert result_qs is qs
    assert keys == []
    assert result_qs.annotations == []


def test_v2_156_bb_02_simple_field_ascending():
    fn = object()
    obj = SimpleNamespace(order_function_lookup={"title": fn})
    qs = _FakeQuerySet()
    result_qs, keys = FunctionOrderMixin.apply_function_ordering(obj, qs, False)
    assert keys == ["_sort_title"]
    assert result_qs.annotations == [{"_sort_title": fn}]


def test_v2_156_bb_03_simple_field_descending():
    fn = object()
    obj = SimpleNamespace(order_function_lookup={"title": fn})
    qs = _FakeQuerySet()
    result_qs, keys = FunctionOrderMixin.apply_function_ordering(obj, qs, True)
    assert keys == ["-_sort_title"]
    assert result_qs.annotations == [{"_sort_title": fn}]


def test_v2_156_bb_04_dunder_field_ascending():
    fn = object()
    obj = SimpleNamespace(order_function_lookup={"speaker__name": fn})
    qs = _FakeQuerySet()
    result_qs, keys = FunctionOrderMixin.apply_function_ordering(obj, qs, False)
    assert keys == ["_sort_speaker_name"]
    assert result_qs.annotations == [{"_sort_speaker_name": fn}]


def test_v2_156_bb_05_multi_dunder_field_descending():
    fn = object()
    obj = SimpleNamespace(order_function_lookup={"a__b__c": fn})
    qs = _FakeQuerySet()
    result_qs, keys = FunctionOrderMixin.apply_function_ordering(obj, qs, True)
    assert keys == ["-_sort_a_b_c"]
    assert result_qs.annotations == [{"_sort_a_b_c": fn}]
