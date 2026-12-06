"""V2-384 (ReviewScoreCategoryForm.get_label_fields) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh (OFAT):
    * Danh sách cấu hình điểm nhãn (self.label_fields): Số lượng phần tử (ε = 1), nom = 3 mục điểm, biên = 0 (không thể < 0), 1, 2
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên):
    * Trường giá trị điểm (self[f"value_{score_id}"])
    * Trường nhãn điểm (self[f"label_{score_id}"])
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.submission.interfaces.forms.review import ReviewScoreCategoryForm

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

class _FakeForm:
    def __init__(self, label_fields, fields):
        self.label_fields = label_fields
        self._fields = fields

    def __getitem__(self, key):
        return self._fields[key]

def test_V2_384_BB_01_empty_label_fields():
    form = _FakeForm(label_fields=[], fields={})
    assert list(ReviewScoreCategoryForm.get_label_fields(form)) == []

def test_V2_384_BB_02_multiple_label_fields_yields_pairs():
    form = _FakeForm(
        label_fields=[
            {"score": SimpleNamespace(id=10)},
            {"score": SimpleNamespace(id=20)},
        ],
        fields={
            "value_10": "v10",
            "label_10": "l10",
            "value_20": "v20",
            "label_20": "l20",
        },
    )
    assert list(ReviewScoreCategoryForm.get_label_fields(form)) == [
        ("v10", "l10"),
        ("v20", "l20"),
    ]

def test_V2_384_BB_03_missing_field_key_raises_key_error():
    form = _FakeForm(
        label_fields=[{"score": SimpleNamespace(id=99)}],
        fields={"value_99": "v99"},
    )
    with pytest.raises(KeyError):
        list(ReviewScoreCategoryForm.get_label_fields(form))

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_384_BB_04_zero_items_boundary():
    form = _FakeForm(label_fields=[], fields={})
    assert list(ReviewScoreCategoryForm.get_label_fields(form)) == []

def test_V2_384_BB_05_one_item_near_boundary():
    form = _FakeForm(
        label_fields=[{"score": SimpleNamespace(id=1)}],
        fields={"value_1": "v1", "label_1": "l1"},
    )
    assert list(ReviewScoreCategoryForm.get_label_fields(form)) == [("v1", "l1")]

def test_V2_384_BB_06_two_items_near_boundary():
    form = _FakeForm(
        label_fields=[
            {"score": SimpleNamespace(id=1)},
            {"score": SimpleNamespace(id=2)},
        ],
        fields={"value_1": "v1", "label_1": "l1", "value_2": "v2", "label_2": "l2"},
    )
    assert list(ReviewScoreCategoryForm.get_label_fields(form)) == [
        ("v1", "l1"),
        ("v2", "l2"),
    ]

def test_V2_384_BB_07_missing_value_key_raises_key_error():
    form = _FakeForm(
        label_fields=[{"score": SimpleNamespace(id=99)}],
        fields={"label_99": "l99"},
    )
    with pytest.raises(KeyError):
        list(ReviewScoreCategoryForm.get_label_fields(form))
