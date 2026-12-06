# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-144` (`PretalxExceptionReporter.user`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/exceptions.py` (dòng 58–64)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_144_PretalxExceptionReporter_user.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-144-WB-01 | `START → 1 → 2 → EXIT` | L60→L61 (Đúng) |
| P2 | V2-144-WB-02 | `START → 1 → 3 → 4 → EXIT` | L60→L62 (Sai); L62→L63 (Đúng) |
| P3 | V2-144-WB-03 | `START → 1 → 3 → 5 → EXIT` | L60→L62 (Sai); L62→L64 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-144-WB-01 | P1 | `test_c2_no_user_returns_empty` | Gọi `test_c2_no_user_returns_empty` | assert _make_reporter(None).user == ''; assert _make_reporter(SimpleNamespace(user=None)).user == '' | L60→L61 (Đúng) | Pass |
| V2-144-WB-02 | P2 | `test_c2_anonymous_user` | req = SimpleNamespace(user=SimpleNamespace(is_anonymous=True)) | assert _make_reporter(req).user == 'an anonymous user' | L60→L62 (Sai); L62→L63 (Đúng) | Pass |
| V2-144-WB-03 | P3 | `test_c2_authenticated_user` | req = SimpleNamespace(user=SimpleNamespace(is_anonymous=False, name='Bob', email='bob@exa… | assert _make_reporter(req).user == 'Bob <bob@example.com>' | L60→L62 (Sai); L62→L64 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_144_PretalxExceptionReporter_user.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_144_PretalxExceptionReporter_user.py
# V2-144 (PretalxExceptionReporter.user) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.exceptions import PretalxExceptionReporter

pytestmark = pytest.mark.unit


def _make_reporter(request):
    reporter = object.__new__(PretalxExceptionReporter)
    reporter.request = request
    return reporter


def test_c2_no_user_returns_empty():
    # L60->L61 (Đúng)
    assert _make_reporter(None).user == ""
    assert _make_reporter(SimpleNamespace(user=None)).user == ""


def test_c2_anonymous_user():
    # L60->L62 (Sai), L62->L63 (Đúng)
    req = SimpleNamespace(user=SimpleNamespace(is_anonymous=True))
    assert _make_reporter(req).user == "an anonymous user"


def test_c2_authenticated_user():
    # L60->L62 (Sai), L62->L64 (Sai)
    req = SimpleNamespace(
        user=SimpleNamespace(is_anonymous=False, name="Bob", email="bob@example.com")
    )
    assert _make_reporter(req).user == "Bob <bob@example.com>"
```
