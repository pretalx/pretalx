"""V2-156 (FunctionOrderMixin.apply_function_ordering) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.order_function_lookup
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): descending, queryset
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.common.tables.columns import FunctionOrderMixin

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
