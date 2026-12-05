# U346 (OrgaTableMixin._clamp_page_size) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from pretalx.common.views import generic
from pretalx.common.views.generic import (
    CRUDView,
    CreateOrUpdateView,
    FormLoggingMixin,
    OrgaTableMixin,
)
from pretalx.common.tables.table import PretalxTable


pytestmark = pytest.mark.unit

def _make_form(*, instance=None, changed=True):
    saved = []

    def save():
        saved.append(instance)

    return SimpleNamespace(
        instance=instance,
        save=save,
        has_changed=lambda: changed,
        saved=saved,
    )


@pytest.mark.parametrize(
    ("max_page_size", "size", "expected"),
    (
        (50, 120, 50),
        (50, 20, 20),
        (0, 120, 120),
        (None, 120, 120),
    ),
)
def test_orga_table_mixin_clamp_page_size(max_page_size, size, expected):
    view = OrgaTableMixin()
    view.max_page_size = max_page_size

    assert view._clamp_page_size(size) == expected
