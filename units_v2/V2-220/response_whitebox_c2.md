# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-220` (`ScheduleViewSet.redirect_version`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/views/schedule.py` (dòng 143–156)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_220_ScheduleViewSet_redirect_version.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-220-WB-01 | `START → 1 → 2 → EXIT` | L150→L151 (Đúng) |
| P2 | V2-220-WB-02 | `START → 1 → 2 → EXIT` | L150→L151 (Đúng) |
| P3 | V2-220-WB-03 | `START → 1 → 3 → EXIT` | L150→L152 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-220-WB-01 | P1 | `test_v2_220_c2_branch_l150_true_no_schedule` | view = SimpleNamespace(event=SimpleNamespace(slug='ev'), has_perm=lambda perm, obj: True); ScheduleViewSet.redirect_version(view, _make_request({'version': 'v1'}), 'ev') | Ném ngoại lệ (pytest.raises(Http404)) | L150→L151 (Đúng) | Pass |
| V2-220-WB-02 | P2 | `test_v2_220_c2_branch_l150_true_no_perm` | view = SimpleNamespace(event=SimpleNamespace(slug='ev'), has_perm=lambda perm, obj: False); ScheduleViewSet.redirect_version(view, _make_request({'latest': 'true'}), 'ev') | Ném ngoại lệ (pytest.raises(Http404)) | L150→L151 (Đúng) | Pass |
| V2-220-WB-03 | P3 | `test_v2_220_c2_branch_l150_false_returns_url` | view = SimpleNamespace(event=SimpleNamespace(slug='ev'), has_perm=lambda perm, obj: True); resp = ScheduleViewSet.redirect_version(view, _make_request({'latest': '1'}), event='ev') | assert isinstance(resp, HttpResponse); assert resp.content == b'https://testserver/api/events/ev/schedules/9/'; assert resp['Content-Type'].startswith('text/plain') | L150→L152 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_220_ScheduleViewSet_redirect_version.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_220_ScheduleViewSet_redirect_version.py
# V2-220 (ScheduleViewSet.redirect_version) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django.http import Http404, HttpResponse

from pretalx.api.views import schedule as schedule_views
from pretalx.api.views.schedule import ScheduleViewSet

pytestmark = pytest.mark.unit


def _make_request(query_params):
    return SimpleNamespace(
        query_params=query_params,
        build_absolute_uri=lambda path: f"https://testserver{path}",
    )


def test_v2_220_c2_branch_l150_true_no_schedule(monkeypatch):
    """Nhánh L150->L151 (Đúng): schedule là None -> raise Http404."""
    monkeypatch.setattr(schedule_views, "get_schedule", lambda event, version: None)
    view = SimpleNamespace(
        event=SimpleNamespace(slug="ev"),
        has_perm=lambda perm, obj: True,
    )

    with pytest.raises(Http404):
        ScheduleViewSet.redirect_version(view, _make_request({"version": "v1"}), "ev")


def test_v2_220_c2_branch_l150_true_no_perm(monkeypatch):
    """Nhánh L150->L151 (Đúng): schedule tồn tại nhưng has_perm=False -> raise Http404."""
    monkeypatch.setattr(
        schedule_views, "get_schedule", lambda event, version: SimpleNamespace(pk=3)
    )
    view = SimpleNamespace(
        event=SimpleNamespace(slug="ev"),
        has_perm=lambda perm, obj: False,
    )

    with pytest.raises(Http404):
        ScheduleViewSet.redirect_version(view, _make_request({"latest": "true"}), "ev")


def test_v2_220_c2_branch_l150_false_returns_url(monkeypatch):
    """Nhánh L150->L152 (Sai): schedule hợp lệ và có quyền xem -> trả HttpResponse text/plain."""
    monkeypatch.setattr(
        schedule_views, "get_schedule", lambda event, version: SimpleNamespace(pk=9)
    )
    monkeypatch.setattr(
        schedule_views,
        "reverse",
        lambda name, kwargs: f"/api/events/{kwargs['event']}/schedules/{kwargs['pk']}/",
    )
    view = SimpleNamespace(
        event=SimpleNamespace(slug="ev"),
        has_perm=lambda perm, obj: True,
    )

    resp = ScheduleViewSet.redirect_version(
        view, _make_request({"latest": "1"}), event="ev"
    )

    assert isinstance(resp, HttpResponse)
    assert resp.content == b"https://testserver/api/events/ev/schedules/9/"
    assert resp["Content-Type"].startswith("text/plain")
```
