"""V2-384 (ReviewScoreCategoryForm.get_label_fields) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.label_fields`, trường `self[f"value_{id}"]`, `self[f"label_{id}"]` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace

import pytest

from pretalx.submission.interfaces.forms.review import ReviewScoreCategoryForm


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
