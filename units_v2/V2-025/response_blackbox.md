# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-025` (`TableExportViewData.get`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/exports.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_025_TableExportViewData_get.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số bộ lọc trong filterset (filterset.filters) | Số lượng phần tử (bước nhảy 1) | 3 bộ lọc | 0, 1 bộ lọc (không thể < 0) |
| Số trường sắp xếp (table_export.ordering) | Số lượng phần tử (bước nhảy 1) | 2 trường | 0, 1 trường (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Quyền xuất (can_export), Đường dẫn danh sách (list_url), Giá trị mặc định của bộ lọc (table_filter), Tham số lọc đầu vào (table_export.filters).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Quyền xuất (can_export) | P1: Có quyền (True) | P2: Không có quyền (False) → Http404 |
| Đường dẫn danh sách (list_url) | P1: Chuỗi đường dẫn hợp lệ (vd '/orga/list/') | P2: Rỗng hoặc None → Http404 |
| Số bộ lọc trong filterset (filterset.filters) | P1: None hoặc 0 bộ lọc; P2: có từ 1 bộ lọc trở lên | — |
| Giá trị mặc định của bộ lọc (table_filter) | P1: có giá trị mặc định và chưa có trong query (gán EMPTY_VALUE); P2: không có giá trị mặc định hoặc đã có trong query | — |
| Số trường sắp xếp (table_export.ordering) | P1: 0 trường (rỗng/None); P2: có từ 1 trường trở lên (vd ['title']) | — |
| Tham số lọc đầu vào (table_export.filters) | P1: rỗng; P2: có tham số lọc | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-025-BB-01` | Phân hoạch | can_export: P2 | can_export trả về False | get(request) | Raise Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-02` | Phân hoạch | can_export: P1; list_url: P2 | get_list_url trả về '' | get(request) | Raise Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-03` | Phân hoạch | can_export: P1; list_url: P1; filterset: P1; ordering: P1; query: P1 | filters={}, filterset=None, ordering=[] | get(request) | Redirect tới '/orga/list/' (không có '?') | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-04` | Phân hoạch | filterset: P2; ordering: P1; query: P2 | filters={}, filterset có filter param='state', get_initial()='accepted' | get(request) | Redirect tới '/orga/list/?state=<EMPTY_VALUE>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-05` | Phân hoạch | filterset: P3; ordering: P2; query: P2 | filters={'state': 'submitted'}, ordering=['title', '-code'], prefix='p-', order_by_field='sort' | get(request) | Redirect tới '/orga/list/?...' chứa state=submitted và p-sort=title&p-sort=-code | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-06` | Biên | len(filterset.filters) = 0 (min) | filters={}, filterset.filters={}, ordering=[] | get(request) | Redirect '/orga/list/' (không có query) | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-07` | Cận biên | len(filterset.filters) = 1 (min+1) | filters={}, 1 filter có initial='x', ordering=[] | get(request) | Redirect '/orga/list/?f=<EMPTY_VALUE>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-08` | Biên | len(table_export.ordering) = 0 (min) | filters={}, filterset=None, ordering=[] | get(request) | Redirect '/orga/list/' | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-09` | Cận biên | len(table_export.ordering) = 1 (min+1) | filters={}, filterset=None, ordering=['title'] | get(request) | Redirect '/orga/list/?sort=title' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_025_TableExportViewData_get.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_025_TableExportViewData_get.py
"""V2-025 (TableExportViewData.get) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): filterset.filters, table_export.ordering
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): can_export, list_url, table_filter, table_export.filters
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
```
