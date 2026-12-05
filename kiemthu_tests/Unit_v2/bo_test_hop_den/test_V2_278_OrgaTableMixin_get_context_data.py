"""V2-278 (OrgaTableMixin.get_context_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): context["table"] (từ super), **kwargs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
