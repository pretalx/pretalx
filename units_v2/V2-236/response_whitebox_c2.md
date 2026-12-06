# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-236` (`url_info`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/context_processors.py` (dòng 25–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_236_url_info.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-236-WB-01 | `START → 1 → 2 → 4 → EXIT` | L26→L31 (Đúng) |
| P2 | V2-236-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L26→L31 (Đúng) |
| P3 | V2-236-WB-03 | `START → 1 → 5 → EXIT` | L26→L36 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-236-WB-01 | P1 | `test_V2_236_C2_branch_L26_true_resolve_ok` | req = SimpleNamespace(resolver_match=SimpleNamespace(namespaces=['orga']), user=SimpleNam… | assert cp.url_info(req) == {'url_name': 'orga.home'} | L26→L31 (Đúng) | Pass |
| V2-236-WB-02 | P2 | `test_V2_236_C2_branch_L26_true_resolve_http404` | req = SimpleNamespace(resolver_match=SimpleNamespace(namespaces=['plugins']), user=Simple… | assert cp.url_info(req) == {'url_name': ''} | L26→L31 (Đúng) | Pass |
| V2-236-WB-03 | P3 | `test_V2_236_C2_branch_L26_false_returns_empty` | req = SimpleNamespace(resolver_match=None, user=SimpleNamespace(is_anonymous=False), path… | assert cp.url_info(req) == {} | L26→L36 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_236_url_info.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_236_url_info.py
# V2-236 (url_info) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.http import Http404

from pretalx.common import context_processors as cp

pytestmark = pytest.mark.unit


def test_V2_236_C2_branch_L26_true_resolve_ok(monkeypatch):
    """Nhánh L26→L31 (Đúng) và nhánh try L32 thành công -> L35."""
    monkeypatch.setattr(cp, "resolve", lambda path: SimpleNamespace(url_name="orga.home"))
    req = SimpleNamespace(
        resolver_match=SimpleNamespace(namespaces=["orga"]),
        user=SimpleNamespace(is_anonymous=False),
        path_info="/orga/",
    )
    assert cp.url_info(req) == {"url_name": "orga.home"}


def test_V2_236_C2_branch_L26_true_resolve_http404(monkeypatch):
    """Nhánh L26→L31 (Đúng) và nhánh except Http404 L33–L34 -> L35."""
    def boom(path):
        raise Http404("missing")

    monkeypatch.setattr(cp, "resolve", boom)
    req = SimpleNamespace(
        resolver_match=SimpleNamespace(namespaces=["plugins"]),
        user=SimpleNamespace(is_anonymous=False),
        path_info="/plugins/missing/",
    )
    assert cp.url_info(req) == {"url_name": ""}


def test_V2_236_C2_branch_L26_false_returns_empty():
    """Nhánh L26→L36 (Sai): điều kiện if sai -> trả về {}."""
    req = SimpleNamespace(
        resolver_match=None,
        user=SimpleNamespace(is_anonymous=False),
        path_info="/",
    )
    assert cp.url_info(req) == {}
```
