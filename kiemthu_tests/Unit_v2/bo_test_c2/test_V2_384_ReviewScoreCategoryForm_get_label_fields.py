from types import SimpleNamespace

from pretalx.submission.interfaces.forms.review import ReviewScoreCategoryForm


class _FakeForm:
    def __init__(self, label_fields, fields):
        self.label_fields = label_fields
        self._fields = fields

    def __getitem__(self, key):
        return self._fields[key]


def test_V2_384_C2_L182_loop_zero_times():
    """Phủ nhánh L182->thoát hàm: vòng lặp 0 lần."""
    form = _FakeForm(label_fields=[], fields={})
    assert list(ReviewScoreCategoryForm.get_label_fields(form)) == []


def test_V2_384_C2_L182_loop_multiple_times():
    """Phủ nhánh L182->L183 (lặp) và L182->thoát hàm: vòng lặp 2 lần."""
    form = _FakeForm(
        label_fields=[
            {"score": SimpleNamespace(id=3)},
            {"score": SimpleNamespace(id=4)},
        ],
        fields={"value_3": "v3", "label_3": "l3", "value_4": "v4", "label_4": "l4"},
    )
    assert list(ReviewScoreCategoryForm.get_label_fields(form)) == [
        ("v3", "l3"),
        ("v4", "l4"),
    ]
