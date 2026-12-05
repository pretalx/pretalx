"""V2-025 (TableExportViewData.get) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `filterset` & `table_filter`, `table_export.ordering` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-025 (TableExportViewData.get) — Bộ test Biên & Cận biên
from types import SimpleNamespace

import pytest
from django.http import QueryDict

from pretalx.common.tables.filters import EMPTY_VALUE
from pretalx.orga.views import exports as exports_views
from pretalx.orga.views.exports import TableExportViewData

pytestmark = pytest.mark.unit


def _setup(monkeypatch, *, filterset=None, ordering=None):
    tc = SimpleNamespace(
        get_list_url=lambda event: "/orga/list/",
        _meta=SimpleNamespace(prefix="", order_by_field="sort"),
    )
    export_obj = SimpleNamespace(table_class=tc, filters={}, ordering=ordering or [])
    monkeypatch.setattr(exports_views, "get_object_or_404", lambda qs, pk: export_obj)
    monkeypatch.setattr(exports_views, "can_export", lambda t, e, u: True)
    monkeypatch.setattr(exports_views, "filters_to_querydict", lambda f: QueryDict(mutable=True))
    monkeypatch.setattr(exports_views, "build_filterset", lambda *a: filterset)
    req = SimpleNamespace(event=SimpleNamespace(table_exports="QS"), user=SimpleNamespace())
    view = SimpleNamespace(kwargs={"pk": 1})
    return view, req


def test_V2_025_BB_06_filterset_0_filters(monkeypatch):
    view, req = _setup(monkeypatch, filterset=SimpleNamespace(filters={}), ordering=[])
    resp = TableExportViewData.get(view, req)
    assert resp["Location"] == "/orga/list/"


def test_V2_025_BB_07_filterset_1_filter_with_initial(monkeypatch):
    flt = SimpleNamespace(param="f", get_initial=lambda: "x")
    view, req = _setup(monkeypatch, filterset=SimpleNamespace(filters={"f": flt}), ordering=[])
    resp = TableExportViewData.get(view, req)
    assert resp["Location"] == f"/orga/list/?f={EMPTY_VALUE}"


def test_V2_025_BB_08_ordering_len_0(monkeypatch):
    view, req = _setup(monkeypatch, filterset=None, ordering=[])
    resp = TableExportViewData.get(view, req)
    assert resp["Location"] == "/orga/list/"


def test_V2_025_BB_09_ordering_len_1(monkeypatch):
    view, req = _setup(monkeypatch, filterset=None, ordering=["title"])
    resp = TableExportViewData.get(view, req)
    assert resp["Location"] == "/orga/list/?sort=title"
