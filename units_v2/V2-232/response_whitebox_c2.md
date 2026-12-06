# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-232` (`SubmissionsEditView.get`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/cfp/views/user.py` (dòng 539–549)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_232_SubmissionsEditView_get.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-232-WB-01 | `START → 1 → 2 → EXIT` | L540→L541 (Đúng) |
| P2 | V2-232-WB-02 | `START → 1 → 3 → EXIT` | L540→L549 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-232-WB-01 | P1 | `test_V2_232_C2_branch_L540_true_htmx_table_content` | captured = {}; request = SimpleNamespace(get_full_path=lambda: '/path/?p=1'); fake_obj = object() (+5 thiết lập) | assert view.object is fake_obj; assert captured == {'template': 'common/includes/table.html#table-content', 'ctx': {'table': fake_table}}; assert resp['HX-Push-Url'] == '/path/?p=1' | L540→L541 (Đúng) | Pass |
| V2-232-WB-02 | P2 | `test_V2_232_C2_branch_L540_false_not_htmx_or_wrong_target` | super_resp = HttpResponse('super'); request = SimpleNamespace(get_full_path=lambda: '/path/'); view = SubmissionsEditView() | assert view.get(request) is super_resp | L540→L549 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_232_SubmissionsEditView_get.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_232_SubmissionsEditView_get.py
# V2-232 (SubmissionsEditView.get) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.http import HttpResponse
from django.views.generic import UpdateView

from pretalx.cfp.views import user as user_views
from pretalx.cfp.views.user import SubmissionsEditView

pytestmark = pytest.mark.unit


def test_V2_232_C2_branch_L540_true_htmx_table_content(monkeypatch):
    """Nhánh L540→L541 (Đúng): is_htmx(request) và target bắt đầu bằng 'table-content'."""
    monkeypatch.setattr(user_views, "is_htmx", lambda req: True)
    monkeypatch.setattr(user_views, "get_htmx_target", lambda req: "table-content")
    captured = {}

    def fake_render(req, template, ctx):
        captured["template"] = template
        captured["ctx"] = ctx
        return HttpResponse("ok")

    monkeypatch.setattr(user_views, "render", fake_render)

    request = SimpleNamespace(get_full_path=lambda: "/path/?p=1")
    fake_obj = object()
    fake_table = object()
    view = SubmissionsEditView()
    view.get_object = lambda: fake_obj
    view.__dict__["signup_table"] = fake_table

    resp = view.get(request)

    assert view.object is fake_obj
    assert captured == {
        "template": "common/includes/table.html#table-content",
        "ctx": {"table": fake_table},
    }
    assert resp["HX-Push-Url"] == "/path/?p=1"


def test_V2_232_C2_branch_L540_false_not_htmx_or_wrong_target(monkeypatch):
    """Nhánh L540→L549 (Sai): không phải HTMX (hoặc target không khớp) -> gọi super().get."""
    monkeypatch.setattr(user_views, "is_htmx", lambda req: False)
    monkeypatch.setattr(user_views, "get_htmx_target", lambda req: "table-content")
    super_resp = HttpResponse("super")
    monkeypatch.setattr(UpdateView, "get", lambda self, req, *a, **kw: super_resp)

    request = SimpleNamespace(get_full_path=lambda: "/path/")
    view = SubmissionsEditView()

    assert view.get(request) is super_resp
```
