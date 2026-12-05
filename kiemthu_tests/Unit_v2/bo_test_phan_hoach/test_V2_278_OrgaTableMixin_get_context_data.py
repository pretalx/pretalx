"""V2-278 (OrgaTableMixin.get_context_data) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: context["table"] (từ super), **kwargs (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-278 (OrgaTableMixin.get_context_data) — Bộ test Phân hoạch
from types import SimpleNamespace

from django.test import RequestFactory
from django_tables2 import SingleTableMixin

from pretalx.common.views.generic import OrgaTableMixin


def _make_mixin():
    mixin = OrgaTableMixin()
    mixin.request = RequestFactory().get("/")
    return mixin


def test_V2_278_BB_01_paginated_table_populates_context(monkeypatch):
    page = SimpleNamespace(has_other_pages=lambda: True)
    paginator = SimpleNamespace(num_pages=3)
    table = SimpleNamespace(page=page, paginator=paginator)

    monkeypatch.setattr(
        SingleTableMixin,
        "get_context_data",
        lambda self, **kwargs: {"table": table, **kwargs},
    )
    ctx = _make_mixin().get_context_data(extra=1)
    assert ctx["extra"] == 1
    assert ctx["page_obj"] is page
    assert ctx["paginator"] is paginator
    assert ctx["is_paginated"] is True


def test_V2_278_BB_02_no_table_in_context(monkeypatch):
    monkeypatch.setattr(
        SingleTableMixin,
        "get_context_data",
        lambda self, **kwargs: dict(kwargs),
    )
    ctx = _make_mixin().get_context_data()
    assert "table" not in ctx
    assert "page_obj" not in ctx
    assert "paginator" not in ctx
    assert "is_paginated" not in ctx


def test_V2_278_BB_03_table_without_page_attr(monkeypatch):
    table = SimpleNamespace()
    monkeypatch.setattr(
        SingleTableMixin,
        "get_context_data",
        lambda self, **kwargs: {"table": table},
    )
    ctx = _make_mixin().get_context_data()
    assert ctx["table"] is table
    assert "page_obj" not in ctx
    assert "paginator" not in ctx
    assert "is_paginated" not in ctx


def test_V2_278_BB_04_table_with_none_page(monkeypatch):
    table = SimpleNamespace(page=None)
    monkeypatch.setattr(
        SingleTableMixin,
        "get_context_data",
        lambda self, **kwargs: {"table": table},
    )
    ctx = _make_mixin().get_context_data()
    assert ctx["table"] is table
    assert "page_obj" not in ctx
    assert "paginator" not in ctx
    assert "is_paginated" not in ctx
