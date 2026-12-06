# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-272` (`CRUDView.permission_denied`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/generic.py` (dòng 340–347)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_272_CRUDView_permission_denied.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-272-WB-01 | `START → 1 → 2 → EXIT` | L341→L346 (Đúng) |
| P2 | V2-272-WB-02 | `START → 1 → 3 → EXIT` | L341→L347 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-272-WB-01 | P1 | `test_c2_branch_L341_L346_returns_login_redirect` | sentinel = object(); captured = []; request = SimpleNamespace(event=SimpleNamespace(slug='conf'), user=SimpleNamespace(is_ano… (+1 thiết lập) | assert CRUDView.permission_denied(view) is sentinel; assert captured == [request] | L341→L346 (Đúng) | Pass |
| V2-272-WB-02 | P2 | `test_c2_branch_L341_L347_raises_http404` | request = SimpleNamespace(user=SimpleNamespace(is_anonymous=True), resolver_match=SimpleN…; view = SimpleNamespace(request=request); CRUDView.permission_denied(view) | Ném ngoại lệ (pytest.raises(Http404)) | L341→L347 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_272_CRUDView_permission_denied.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_272_CRUDView_permission_denied.py
# V2-272 (CRUDView.permission_denied) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django.http import Http404

from pretalx.common.views import generic as generic_module
from pretalx.common.views.generic import CRUDView

pytestmark = pytest.mark.unit


def test_c2_branch_L341_L346_returns_login_redirect(monkeypatch):
    sentinel = object()
    captured = []
    monkeypatch.setattr(
        generic_module,
        "get_login_redirect",
        lambda req: (captured.append(req) or sentinel),
    )
    request = SimpleNamespace(
        event=SimpleNamespace(slug="conf"),
        user=SimpleNamespace(is_anonymous=True),
        resolver_match=SimpleNamespace(namespaces=["cfp", "event"]),
    )
    view = SimpleNamespace(request=request)

    assert CRUDView.permission_denied(view) is sentinel
    assert captured == [request]


def test_c2_branch_L341_L347_raises_http404():
    request = SimpleNamespace(
        user=SimpleNamespace(is_anonymous=True),
        resolver_match=SimpleNamespace(namespaces=["cfp"]),
    )
    view = SimpleNamespace(request=request)

    with pytest.raises(Http404):
        CRUDView.permission_denied(view)
```
