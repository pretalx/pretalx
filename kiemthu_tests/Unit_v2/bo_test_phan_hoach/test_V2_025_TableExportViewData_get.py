"""V2-025 (TableExportViewData.get) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `filterset` & `table_filter`, `table_export.ordering`, Quyền xuất (`can_export`), `list_url` (`table_class.get_list_url`), `query` sau tổng hợp (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-025 (TableExportViewData.get) — Bộ test Phân hoạch
from types import SimpleNamespace

import pytest
from django.http import Http404, QueryDict

from pretalx.common.tables.filters import EMPTY_VALUE
from pretalx.orga.views import exports as exports_views
from pretalx.orga.views.exports import TableExportViewData

pytestmark = pytest.mark.unit


def _make_table_class(list_url="/orga/list/", prefix="", order_by_field="sort"):
    return SimpleNamespace(
        get_list_url=lambda event: list_url,
        _meta=SimpleNamespace(prefix=prefix, order_by_field=order_by_field),
    )


def _setup(monkeypatch, *, can_export_val=True, list_url="/orga/list/", filters=None,
           filterset=None, ordering=None, prefix="", order_by_field="sort"):
    tc = _make_table_class(list_url=list_url, prefix=prefix, order_by_field=order_by_field)
    export_obj = SimpleNamespace(
        table_class=tc,
        filters=filters or {},
        ordering=ordering or [],
    )
    monkeypatch.setattr(exports_views, "get_object_or_404", lambda qs, pk: export_obj)
    monkeypatch.setattr(exports_views, "can_export", lambda t, e, u: can_export_val)

    def _to_qd(f):
        qd = QueryDict(mutable=True)
        for k, v in (f or {}).items():
            qd[k] = v
        return qd

    monkeypatch.setattr(exports_views, "filters_to_querydict", _to_qd)
    monkeypatch.setattr(exports_views, "build_filterset", lambda *a: filterset)
    req = SimpleNamespace(event=SimpleNamespace(table_exports="QS"), user=SimpleNamespace())
    view = SimpleNamespace(kwargs={"pk": 1})
    return view, req


def test_V2_025_BB_01_cannot_export_raises_404(monkeypatch):
    view, req = _setup(monkeypatch, can_export_val=False)
    with pytest.raises(Http404):
        TableExportViewData.get(view, req)


def test_V2_025_BB_02_empty_list_url_raises_404(monkeypatch):
    view, req = _setup(monkeypatch, list_url="")
    with pytest.raises(Http404):
        TableExportViewData.get(view, req)


def test_V2_025_BB_03_empty_query_redirects_plain_url(monkeypatch):
    view, req = _setup(monkeypatch, filters={}, filterset=None, ordering=[])
    resp = TableExportViewData.get(view, req)
    assert resp.status_code == 302
    assert resp["Location"] == "/orga/list/"


def test_V2_025_BB_04_filterset_initial_not_in_query_sets_empty_value(monkeypatch):
    flt = SimpleNamespace(param="state", get_initial=lambda: "accepted")
    fs = SimpleNamespace(filters={"state": flt})
    view, req = _setup(monkeypatch, filters={}, filterset=fs, ordering=[])
    resp = TableExportViewData.get(view, req)
    assert resp.status_code == 302
    assert resp["Location"] == f"/orga/list/?state={EMPTY_VALUE}"


def test_V2_025_BB_05_filters_and_ordering_redirect(monkeypatch):
    flt = SimpleNamespace(param="state", get_initial=lambda: "accepted")
    fs = SimpleNamespace(filters={"state": flt})
    view, req = _setup(
        monkeypatch,
        filters={"state": "submitted"},
        filterset=fs,
        ordering=["title", "-code"],
        prefix="p-",
        order_by_field="sort",
    )
    resp = TableExportViewData.get(view, req)
    assert resp.status_code == 302
    loc = resp["Location"]
    assert loc.startswith("/orga/list/?")
    assert "state=submitted" in loc
    assert "p-sort=title" in loc
    assert "p-sort=-code" in loc
