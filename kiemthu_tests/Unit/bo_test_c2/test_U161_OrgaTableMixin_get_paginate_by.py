# U161 (OrgaTableMixin.get_paginate_by) — Bộ test Hộp trắng (C2)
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


def test_orga_table_mixin_get_paginate_by_returns_none_when_table_class_without_saved_size():
    class View(OrgaTableMixin):
        table_class = PretalxTable

    assert View().get_paginate_by() is None


def test_orga_table_mixin_get_paginate_by_prefers_requested_size_over_saved():
    class View(OrgaTableMixin):
        table_class = PretalxTable
        _table_page_size = 25
        max_page_size = 100
        request = RequestFactory().get("/?page_size=40")

    assert View().get_paginate_by() == 40


def test_orga_table_mixin_get_paginate_by_falls_back_to_paginate_by_and_default():
    class ViewWithPaginateBy(OrgaTableMixin):
        table_class = None
        paginate_by = 30
        request = RequestFactory().get("/")

    class ViewDefault(OrgaTableMixin):
        table_class = None
        request = RequestFactory().get("/")

    assert ViewWithPaginateBy().get_paginate_by() == 30
    assert ViewDefault().get_paginate_by() == OrgaTableMixin.DEFAULT_PAGINATION
