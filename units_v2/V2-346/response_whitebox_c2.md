# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-346` (`OrganiserDetail.get_context_data`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 336–343)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_346_OrganiserDetail_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-346-WB-01 | `START → 1 → 2 → 3 → EXIT` | L338→L341 (Đúng) |
| P2 | V2-346-WB-02 | `START → 1 → 3 → EXIT` | L338→L342 (Sai) |
| P3 | V2-346-WB-03 | `START → 1 → 3 → EXIT` | L338→L342 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-346-WB-01 | P1 | `test_organiser_detail_get_context_data_admin_with_organiser` | view = OrganiserDetail(); view.request = SimpleNamespace(user=SimpleNamespace(is_administrator=True, has_perm=lambd…; ctx = view.get_context_data() | assert ctx['submit_buttons_extra'] == ['delete:/orga/org/delete/']; assert ctx['submit_buttons'] == ['save-btn'] | L338→L341 (Đúng) | Pass |
| V2-346-WB-02 | P2 | `test_organiser_detail_get_context_data_without_delete_button[False-True]` | Tham số (is_admin, has_organiser) = (False, True); view = OrganiserDetail(); request = SimpleNamespace(user=SimpleNamespace(is_administrator=is_admin, has_perm=lambda…; view.request = request (+1 thiết lập) | assert 'submit_buttons_extra' not in ctx; assert ctx['submit_buttons'] == ['save-btn'] | L338→L342 (Sai) | Pass |
| V2-346-WB-03 | P3 | `test_organiser_detail_get_context_data_without_delete_button[True-False]` | Tham số (is_admin, has_organiser) = (True, False); view = OrganiserDetail(); request = SimpleNamespace(user=SimpleNamespace(is_administrator=is_admin, has_perm=lambda…; view.request = request (+1 thiết lập) | assert 'submit_buttons_extra' not in ctx; assert ctx['submit_buttons'] == ['save-btn'] | L338→L342 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_346_OrganiserDetail_get_context_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_346_OrganiserDetail_get_context_data.py
# U291 (OrganiserDetail.get_context_data) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import RequestFactory
from pretalx.orga.views import organiser as organiser_views
from pretalx.orga.views.organiser import OrganiserDetail, TeamMemberDelete


pytestmark = pytest.mark.unit

def _make_team_member_delete(monkeypatch, warnings=None, error=None):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)

    recorded = {"success": [], "warning": [], "error": [], "removed": []}
    monkeypatch.setattr(
        organiser_views.messages,
        "success",
        lambda req, msg: recorded["success"].append(str(msg)),
    )
    monkeypatch.setattr(
        organiser_views.messages,
        "warning",
        lambda req, msg: recorded["warning"].append(str(msg)),
    )
    monkeypatch.setattr(
        organiser_views.messages,
        "error",
        lambda req, msg: recorded["error"].append(str(msg)),
    )

    def fake_remove(*, team, member, actor):
        if error is not None:
            raise error
        recorded["removed"].append((team, member, actor))

    monkeypatch.setattr(organiser_views, "remove_team_member", fake_remove)
    monkeypatch.setattr(
        organiser_views,
        "check_access_permissions",
        lambda org: warnings or [],
    )

    view = TeamMemberDelete()
    view.team = SimpleNamespace(orga_urls=SimpleNamespace(base="/orga/teams/1/"))
    view.member = SimpleNamespace(pk=2)
    view.request = RequestFactory().post("/orga/teams/1/delete/2/")
    view.request.user = SimpleNamespace(pk=1)
    view.request.organiser = SimpleNamespace(pk=10)
    return view, recorded


def test_organiser_detail_get_context_data_admin_with_organiser(monkeypatch):
    monkeypatch.setattr(
        organiser_views.CreateOrUpdateView,
        "get_context_data",
        lambda self, **kwargs: {},
    )
    monkeypatch.setattr(
        organiser_views, "delete_link", lambda url: f"delete:{url}"
    )
    monkeypatch.setattr(organiser_views, "Button", lambda: "save-btn")

    view = OrganiserDetail()
    view.request = SimpleNamespace(
        user=SimpleNamespace(is_administrator=True, has_perm=lambda *a: True),
        organiser=SimpleNamespace(orga_urls=SimpleNamespace(delete="/orga/org/delete/")),
    )

    ctx = view.get_context_data()

    assert ctx["submit_buttons_extra"] == ["delete:/orga/org/delete/"]
    assert ctx["submit_buttons"] == ["save-btn"]


@pytest.mark.parametrize(
    ("is_admin", "has_organiser"),
    ((False, True), (True, False)),
)
def test_organiser_detail_get_context_data_without_delete_button(
    monkeypatch, is_admin, has_organiser
):
    monkeypatch.setattr(
        organiser_views.CreateOrUpdateView,
        "get_context_data",
        lambda self, **kwargs: {},
    )
    monkeypatch.setattr(organiser_views, "Button", lambda: "save-btn")

    view = OrganiserDetail()
    request = SimpleNamespace(
        user=SimpleNamespace(is_administrator=is_admin, has_perm=lambda *a: True)
    )
    if has_organiser:
        request.organiser = SimpleNamespace(
            orga_urls=SimpleNamespace(delete="/orga/org/delete/")
        )
    view.request = request

    ctx = view.get_context_data()

    assert "submit_buttons_extra" not in ctx
    assert ctx["submit_buttons"] == ["save-btn"]
```
