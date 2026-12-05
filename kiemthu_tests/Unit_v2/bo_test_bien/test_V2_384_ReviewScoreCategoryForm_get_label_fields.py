"""V2-384 (ReviewScoreCategoryForm.get_label_fields) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.label_fields` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace

from pretalx.submission.interfaces.forms.review import ReviewScoreCategoryForm


class _FakeForm:
    def __init__(self, label_fields, fields):
        self.label_fields = label_fields
        self._fields = fields

    def __getitem__(self, key):
        return self._fields[key]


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
