# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-353` (`SubmissionContent.object`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/submission.py` (dòng 543–551)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_353_SubmissionContent_object.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-353-WB-01 | `START → 1 → 2 → 3 → EXIT` | L549→L550 (Đúng) |
| P2 | V2-353-WB-02 | `START → 1 → 2 → 4 → EXIT` | L549→L551 (Sai) |
| P3 | V2-353-WB-03 | `START → 1 → EXIT` | — |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-353-WB-01 | P1 | `test_c2_branch_L549_to_L550_http404_new_path_returns_none` | view = SubmissionContent(); view.kwargs = {}; view.get_queryset = lambda: object() (+1 thiết lập) | assert view.object is None | L549→L550 (Đúng) | Pass |
| V2-353-WB-02 | P2 | `test_c2_branch_L549_to_L551_http404_other_path_returns_not_found` | err = Http404('missing'); view = SubmissionContent(); view.kwargs = {'code': 'MISSING'} (+2 thiết lập) | assert view.object is err | L549→L551 (Sai) | Pass |
| V2-353-WB-03 | P3 | `test_c2_try_succeeds_returns_submission` | sub = SimpleNamespace(pk=9, code='XYZ'); view = SubmissionContent(); view.kwargs = {'code': 'XYZ'} (+2 thiết lập) | assert view.object is sub | — | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_353_SubmissionContent_object.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_353_SubmissionContent_object.py
# V2-353 (SubmissionContent.object) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.http import Http404

from pretalx.orga.views import submission as submission_views
from pretalx.orga.views.submission import SubmissionContent

pytestmark = pytest.mark.unit


def test_c2_try_succeeds_returns_submission(monkeypatch):
    """Phủ nhánh L544->EXIT (try thành công): trả về đối tượng tìm thấy."""
    sub = SimpleNamespace(pk=9, code="XYZ")
    monkeypatch.setattr(submission_views, "get_object_or_404", lambda qs, **kw: sub)

    view = SubmissionContent()
    view.kwargs = {"code": "XYZ"}
    view.get_queryset = lambda: object()
    view.request = SimpleNamespace(path="/orga/event/e/submissions/XYZ/")

    assert view.object is sub


def test_c2_branch_L549_to_L550_http404_new_path_returns_none(monkeypatch):
    """Phủ nhánh L549->L550 (Đúng): except Http404 và path kết thúc '/new' -> return None."""
    monkeypatch.setattr(
        submission_views,
        "get_object_or_404",
        MagicMock(side_effect=Http404("missing")),
    )

    view = SubmissionContent()
    view.kwargs = {}
    view.get_queryset = lambda: object()
    view.request = SimpleNamespace(path="/orga/event/e/submissions/new///")

    assert view.object is None


def test_c2_branch_L549_to_L551_http404_other_path_returns_not_found(monkeypatch):
    """Phủ nhánh L549->L551 (Sai): except Http404 và path không kết thúc '/new' -> return not_found."""
    err = Http404("missing")
    monkeypatch.setattr(
        submission_views,
        "get_object_or_404",
        MagicMock(side_effect=err),
    )

    view = SubmissionContent()
    view.kwargs = {"code": "MISSING"}
    view.get_queryset = lambda: object()
    view.request = SimpleNamespace(path="/orga/event/e/submissions/new-draft/")

    assert view.object is err
```
