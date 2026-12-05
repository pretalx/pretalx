# V2-025 (TableExportViewData.get) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django.http import Http404, QueryDict

from pretalx.common.tables.filters import EMPTY_VALUE
from pretalx.orga.views import exports as exports_views
from pretalx.orga.views.exports import TableExportViewData

pytestmark = pytest.mark.unit


def _setup(monkeypatch, *, can_export_val=True, list_url="/orga/list/", filters=None,
           filterset=None, ordering=None):
    tc = SimpleNamespace(
        get_list_url=lambda event: list_url,
        _meta=SimpleNamespace(prefix="", order_by_field="sort"),
    )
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


def test_c2_L167_true_cannot_export(monkeypatch):
    """Phủ nhánh: L167->L168 (Đúng)."""
    view, req = _setup(monkeypatch, can_export_val=False)
    with pytest.raises(Http404):
        TableExportViewData.get(view, req)


def test_c2_L167_false_L170_true_no_list_url(monkeypatch):
    """Phủ nhánh: L167->L169 (Sai), L170->L171 (Đúng)."""
    view, req = _setup(monkeypatch, list_url=None)
    with pytest.raises(Http404):
        TableExportViewData.get(view, req)


def test_c2_L176_false_L183_false_L188_true(monkeypatch):
    """Phủ nhánh: L170->L172 (Sai), L176->L183 (Sai), L183->L188 (Sai), L188->L189 (Đúng)."""
    view, req = _setup(monkeypatch, filterset=None, ordering=[])
    resp = TableExportViewData.get(view, req)
    assert resp["Location"] == "/orga/list/"


def test_c2_L176_true_L177_loop_L178_true_and_false_L183_true_L188_false(monkeypatch):
    """Phủ nhánh: L176->L177 (Đúng), L177->L178 (lặp), L177->L183 (thoát vòng lặp),
    L178->L182 (Đúng), L178->L177 (Sai), L183->L184 (Đúng), L188->L190 (Sai)."""
    f_add = SimpleNamespace(param="a", get_initial=lambda: "init_a")
    f_skip = SimpleNamespace(param="b", get_initial=lambda: None)
    fs = SimpleNamespace(filters={"a": f_add, "b": f_skip})
    view, req = _setup(monkeypatch, filterset=fs, ordering=["title"])
    resp = TableExportViewData.get(view, req)
    loc = resp["Location"]
    assert f"a={EMPTY_VALUE}" in loc
    assert "b=" not in loc
    assert "sort=title" in loc
