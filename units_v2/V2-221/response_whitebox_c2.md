# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-221` (`ScheduleViewSet.get_exporter`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/views/schedule.py` (dòng 225–230)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_221_ScheduleViewSet_get_exporter.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-221-WB-01 | `START → 1 → 2 → EXIT` | L228→L229 (Đúng) |
| P2 | V2-221-WB-02 | `START → 1 → 3 → EXIT` | L228→L230 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-221-WB-01 | P1 | `test_v2_221_c2_branch_l228_true_raises_404` | view = SimpleNamespace(get_object=lambda: SimpleNamespace(pk=1)); ScheduleViewSet.get_exporter(view, SimpleNamespace(), 'ev', pk=1, name='none') | Ném ngoại lệ (pytest.raises(Http404)) | L228→L229 (Đúng) | Pass |
| V2-221-WB-02 | P2 | `test_v2_221_c2_branch_l228_false_returns_response` | expected = HttpResponse('ok'); view = SimpleNamespace(get_object=lambda: SimpleNamespace(pk=1)); result = ScheduleViewSet.get_exporter(view, SimpleNamespace(), 'ev', pk=1, name='schedule… | assert result is expected | L228→L230 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_221_ScheduleViewSet_get_exporter.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_221_ScheduleViewSet_get_exporter.py
# V2-221 (ScheduleViewSet.get_exporter) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django.http import Http404, HttpResponse

from pretalx.api.views import schedule as schedule_views
from pretalx.api.views.schedule import ScheduleViewSet

pytestmark = pytest.mark.unit


def test_v2_221_c2_branch_l228_true_raises_404(monkeypatch):
    """Nhánh L228->L229 (Đúng): response là None -> raise Http404."""
    monkeypatch.setattr(
        schedule_views,
        "get_schedule_exporter_content",
        lambda request, name, schedule: None,
    )
    view = SimpleNamespace(get_object=lambda: SimpleNamespace(pk=1))

    with pytest.raises(Http404):
        ScheduleViewSet.get_exporter(view, SimpleNamespace(), "ev", pk=1, name="none")


def test_v2_221_c2_branch_l228_false_returns_response(monkeypatch):
    """Nhánh L228->L230 (Sai): response hợp lệ -> return response."""
    expected = HttpResponse("ok")
    monkeypatch.setattr(
        schedule_views,
        "get_schedule_exporter_content",
        lambda request, name, schedule: expected,
    )
    view = SimpleNamespace(get_object=lambda: SimpleNamespace(pk=1))

    result = ScheduleViewSet.get_exporter(
        view, SimpleNamespace(), "ev", pk=1, name="schedule.json"
    )

    assert result is expected
```
