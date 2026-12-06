# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-345` (`TeamMemberDelete.post`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 289–304)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_345_TeamMemberDelete_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-345-WB-01 | `START → 1 → 2 → 4 → 5 → 4 → 6 → EXIT` | L302→L303 (lặp); L302→L304 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-345-WB-01 | P1 | `test_team_member_delete_post_success_with_warnings` | view, recorded = _make_team_member_delete(monkeypatch, warnings=[('perm', 'Warning 1'), (…; response = view.post(view.request) | assert response.status_code == 302; assert response.url == '/orga/teams/1/'; assert len(recorded['removed']) == 1 (+3 assert) | L302→L303 (lặp); L302→L304 (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_345_TeamMemberDelete_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_345_TeamMemberDelete_post.py
# U290 (TeamMemberDelete.post) — Bộ test Hộp trắng (C2)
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


def test_team_member_delete_post_success_with_warnings(monkeypatch):
    view, recorded = _make_team_member_delete(
        monkeypatch, warnings=[("perm", "Warning 1"), ("perm2", "Warning 2")]
    )

    response = view.post(view.request)

    assert response.status_code == 302
    assert response.url == "/orga/teams/1/"
    assert len(recorded["removed"]) == 1
    assert len(recorded["success"]) == 1
    assert recorded["warning"] == ["Warning 1", "Warning 2"]
    assert recorded["error"] == []
```
