"""V2-156 (FunctionOrderMixin.apply_function_ordering) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.order_function_lookup` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace

from pretalx.common.tables.columns import FunctionOrderMixin


class _FakeQuerySet:
    def __init__(self, annotations=None):
        self.annotations = list(annotations or [])

    def annotate(self, **kwargs):
        return _FakeQuerySet([*self.annotations, kwargs])


def test_v2_156_bb_06_boundary_zero_entries():
    obj = SimpleNamespace(order_function_lookup={})
    qs = _FakeQuerySet()
    result_qs, keys = FunctionOrderMixin.apply_function_ordering(obj, qs, True)
    assert result_qs is qs
    assert keys == []
    assert len(result_qs.annotations) == 0


def test_v2_156_bb_07_boundary_one_entry():
    fn1 = object()
    obj = SimpleNamespace(order_function_lookup={"name": fn1})
    qs = _FakeQuerySet()
    result_qs, keys = FunctionOrderMixin.apply_function_ordering(obj, qs, False)
    assert keys == ["_sort_name"]
    assert result_qs.annotations == [{"_sort_name": fn1}]


def test_v2_156_bb_08_boundary_two_entries():
    fn1, fn2 = object(), object()
    obj = SimpleNamespace(
        order_function_lookup={"first": fn1, "second__val": fn2}
    )
    qs = _FakeQuerySet()
    result_qs, keys = FunctionOrderMixin.apply_function_ordering(obj, qs, True)
    assert keys == ["-_sort_first", "-_sort_second_val"]
    assert result_qs.annotations == [
        {"_sort_first": fn1},
        {"_sort_second_val": fn2},
    ]
