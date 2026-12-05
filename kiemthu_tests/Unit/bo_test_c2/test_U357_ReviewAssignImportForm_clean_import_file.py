# U357 (ReviewAssignImportForm.clean_import_file) — Bộ test Hộp trắng (C2)
import io
from types import SimpleNamespace
import pytest
from django import forms
from pretalx.orga.forms import review as review_forms


pytestmark = pytest.mark.unit

class _DummyQuerySet:
    def __init__(self, items=None):
        self._items = list(items or [])
        self.ordered_by = None
        self.prefetched = []
        self.selected = []

    def order_by(self, field):
        self.ordered_by = field
        return self

    def prefetch_related(self, *fields):
        self.prefetched.extend(fields)
        return self

    def select_related(self, *fields):
        self.selected.extend(fields)
        return self

    def exists(self):
        return bool(self._items)

    def all(self):
        return list(self._items)

    def __iter__(self):
        return iter(self._items)


@pytest.mark.parametrize(
    "bad_file",
    (
        io.StringIO("{not valid json"),
        io.BytesIO(b"\xff\xfe\x00"),
    ),
)
def test_review_assign_import_form_clean_import_file_rejects_invalid_json(bad_file):
    form = object.__new__(review_forms.ReviewAssignImportForm)
    form.cleaned_data = {"import_file": bad_file}

    with pytest.raises(forms.ValidationError):
        form.clean_import_file()
