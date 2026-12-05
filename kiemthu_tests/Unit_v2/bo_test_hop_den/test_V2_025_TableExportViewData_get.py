"""V2-025 (TableExportViewData.get) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): filterset & table_filter, table_export.ordering, `filterset` & `table_filter`
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Quyền xuất (can_export), list_url (table_class.get_list_url), query sau tổng hợp, Quyền xuất (`can_export`), `list_url` (`table_class.get_list_url`), `query` sau tổng hợp
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.http import Http404, QueryDict
from pretalx.common.tables.filters import EMPTY_VALUE
from pretalx.orga.views import exports as exports_views
from pretalx.orga.views.exports import TableExportViewData
from django.http import QueryDict

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _setup_bva(monkeypatch, *, filterset=None, ordering=None):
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
    view, req = _setup_bva(monkeypatch, filterset=SimpleNamespace(filters={}), ordering=[])
    resp = TableExportViewData.get(view, req)
    assert resp["Location"] == "/orga/list/"

def test_V2_025_BB_07_filterset_1_filter_with_initial(monkeypatch):
    flt = SimpleNamespace(param="f", get_initial=lambda: "x")
    view, req = _setup_bva(monkeypatch, filterset=SimpleNamespace(filters={"f": flt}), ordering=[])
    resp = TableExportViewData.get(view, req)
    assert resp["Location"] == f"/orga/list/?f={EMPTY_VALUE}"

def test_V2_025_BB_08_ordering_len_0(monkeypatch):
    view, req = _setup_bva(monkeypatch, filterset=None, ordering=[])
    resp = TableExportViewData.get(view, req)
    assert resp["Location"] == "/orga/list/"

def test_V2_025_BB_09_ordering_len_1(monkeypatch):
    view, req = _setup_bva(monkeypatch, filterset=None, ordering=["title"])
    resp = TableExportViewData.get(view, req)
    assert resp["Location"] == "/orga/list/?sort=title"
