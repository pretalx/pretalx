# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-156` (`FunctionOrderMixin.apply_function_ordering`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_156_FunctionOrderMixin_apply_function_ordering.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số trường sắp xếp trong self.order_function_lookup | Số lượng phần tử (bước nhảy 1) | 2 trường | 0 (rỗng, không thể < 0), 1 (1 trường), 2 (2 trường) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Hướng sắp xếp giảm dần (`descending`), Tập truy vấn (`queryset`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bảng ánh xạ hàm sắp xếp (self.order_function_lookup) | P1: từ điển rỗng {} → không gọi annotate, trả về (queryset, []); P2: từ điển có tên trường đơn (vd 'title'); P3: từ điển có tên trường lồng nhau chứa '__' (vd 'speaker__name') | Không có |
| Hướng sắp xếp giảm dần (descending) | P1: False (tăng dần) → khóa không có dấu '-'; P2: True (giảm dần) → khóa có tiền tố '-' | Không có |
| Tập truy vấn (queryset) | P1: đối tượng hỗ trợ gọi annotate(**kwargs) trả về queryset mới | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-156-BB-01` | Phân hoạch | order_function_lookup: P1 ({}); descending: P1 | self.order_function_lookup = {} | apply_function_ordering(self, qs, False) | (qs, []), không gọi annotate | Đúng như kết quả mong đợi | **Pass** |
| `V2-156-BB-02` | Phân hoạch | order_function_lookup: P2; descending: P1 | self.order_function_lookup = {'title': fn} | apply_function_ordering(self, qs, False) | Annotate _sort_title=fn, trả về (annotated_qs, ['_sort_title']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-156-BB-03` | Phân hoạch | order_function_lookup: P2; descending: P2 | self.order_function_lookup = {'title': fn} | apply_function_ordering(self, qs, True) | Annotate _sort_title=fn, trả về (annotated_qs, ['-_sort_title']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-156-BB-04` | Phân hoạch | order_function_lookup: P3 (chứa '__'); descending: P1 | self.order_function_lookup = {'speaker__name': fn} | apply_function_ordering(self, qs, False) | Annotate _sort_speaker_name=fn, trả về (annotated_qs, ['_sort_speaker_name']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-156-BB-05` | Phân hoạch | order_function_lookup: P3 (chứa '__'); descending: P2 | self.order_function_lookup = {'a__b__c': fn} | apply_function_ordering(self, qs, True) | Annotate _sort_a_b_c=fn, trả về (annotated_qs, ['-_sort_a_b_c']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-156-BB-06` | Biên | len(order_function_lookup) = 0 (min, vòng lặp 0 lần) | self.order_function_lookup = {} | apply_function_ordering(self, qs, True) | (qs, []), 0 lần gọi annotate | Đúng như kết quả mong đợi | **Pass** |
| `V2-156-BB-07` | Cận biên | len(order_function_lookup) = 1 (min+1, vòng lặp 1 lần) | self.order_function_lookup = {'name': fn1} | apply_function_ordering(self, qs, False) | order_keys == ['_sort_name'], 1 lần gọi annotate | Đúng như kết quả mong đợi | **Pass** |
| `V2-156-BB-08` | Cận biên | len(order_function_lookup) = 2 (nhiều phần tử, vòng lặp 2 lần) | self.order_function_lookup = {'first': fn1, 'second__val': fn2} | apply_function_ordering(self, qs, True) | order_keys == ['-_sort_first', '-_sort_second_val'], 2 lần gọi annotate | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_156_FunctionOrderMixin_apply_function_ordering.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_156_FunctionOrderMixin_apply_function_ordering.py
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
```
