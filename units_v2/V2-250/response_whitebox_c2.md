# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-250` (`get_language_from_user`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/middleware/locale.py` (dòng 41–43)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_250_get_language_from_user.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-250-WB-01 | `START → 1 → 2 → EXIT` | L42→L43 (Đúng) |
| P2 | V2-250-WB-02 | `START → 1 → EXIT` | L42→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-250-WB-01 | P1 | `test_v2_250_c2_branch_true_authenticated` | calls = []; request = SimpleNamespace(user=SimpleNamespace(is_authenticated=True, locale='de')) | assert locale_mod.get_language_from_user(request, ['en', 'de']) == 'de'; assert calls == [('de', ['en', 'de'])] | L42→L43 (Đúng) | Pass |
| V2-250-WB-02 | P2 | `test_v2_250_c2_branch_false_unauthenticated` | calls = []; request = SimpleNamespace(user=SimpleNamespace(is_authenticated=False, locale='en')) | assert locale_mod.get_language_from_user(request, ['en', 'de']) is None; assert calls == [] | L42→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_250_get_language_from_user.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_250_get_language_from_user.py
# V2-250 (get_language_from_user) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.middleware import locale as locale_mod

pytestmark = pytest.mark.unit


def test_v2_250_c2_branch_true_authenticated(monkeypatch):
    """Phủ nhánh 1: L42→L43 (Đúng: request.user.is_authenticated là True)."""
    calls = []

    def fake_validate(value, supported):
        calls.append((value, supported))
        return "de"

    monkeypatch.setattr(locale_mod, "validate_language", fake_validate)
    request = SimpleNamespace(
        user=SimpleNamespace(is_authenticated=True, locale="de")
    )
    assert locale_mod.get_language_from_user(request, ["en", "de"]) == "de"
    assert calls == [("de", ["en", "de"])]


def test_v2_250_c2_branch_false_unauthenticated(monkeypatch):
    """Phủ nhánh 2: L42→thoát hàm (Sai: request.user.is_authenticated là False)."""
    calls = []
    monkeypatch.setattr(
        locale_mod, "validate_language", lambda *a, **kw: calls.append((a, kw))
    )
    request = SimpleNamespace(
        user=SimpleNamespace(is_authenticated=False, locale="en")
    )
    assert locale_mod.get_language_from_user(request, ["en", "de"]) is None
    assert calls == []
```
