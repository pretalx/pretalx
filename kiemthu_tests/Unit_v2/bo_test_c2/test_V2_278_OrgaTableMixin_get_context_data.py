# V2-278 (OrgaTableMixin.get_context_data) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django.test import RequestFactory
from django_tables2 import SingleTableMixin

from pretalx.common.views.generic import OrgaTableMixin

pytestmark = pytest.mark.unit


def _make_mixin():
    mixin = OrgaTableMixin()
    mixin.request = RequestFactory().get("/")
    return mixin


def test_c2_branch_L746_L751_table_has_page(monkeypatch):
    page = SimpleNamespace(has_other_pages=lambda: False)
    paginator = SimpleNamespace(num_pages=1)
    table = SimpleNamespace(page=page, paginator=paginator)

    monkeypatch.setattr(
        SingleTableMixin,
        "get_context_data",
        lambda self, **kwargs: {"table": table, **kwargs},
    )
    ctx = _make_mixin().get_context_data(flag="ok")
    assert ctx["flag"] == "ok"
    assert ctx["page_obj"] is page
    assert ctx["paginator"] is paginator
    assert ctx["is_paginated"] is False


def test_c2_branch_L746_L754_table_missing_or_unpaginated(monkeypatch):
    monkeypatch.setattr(
        SingleTableMixin,
        "get_context_data",
        lambda self, **kwargs: {"table": None},
    )
    ctx = _make_mixin().get_context_data()
    assert ctx["table"] is None
    assert "page_obj" not in ctx
    assert "paginator" not in ctx
    assert "is_paginated" not in ctx
