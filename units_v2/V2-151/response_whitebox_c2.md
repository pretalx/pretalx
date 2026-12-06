# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-151` (`default_activitylog_object_link`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/log.py` (dòng 636–642)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_151_default_activitylog_object_link.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-151-WB-01 | `START → 1 → 3 → EXIT` | L637→L639 (Sai); L641→thoát hàm (Sai) |
| P2 | V2-151-WB-02 | `START → 1 → 2 → EXIT` | L637→L638 (Đúng) |
| P3 | V2-151-WB-03 | `START → 1 → 3 → 4 → EXIT` | L637→L639 (Sai); L641→L642 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-151-WB-01 | P1 | `test_c2_content_object_empty_text_and_whitespace_link` | al = SimpleNamespace(content_object=object()) | assert log_mod.default_activitylog_object_link(None, al) is None | L637→L639 (Sai); L641→thoát hàm (Sai) | Pass |
| V2-151-WB-02 | P2 | `test_c2_no_content_object` | Gọi `test_c2_no_content_object` | assert log_mod.default_activitylog_object_link(None, SimpleNamespace(content_object=None)) is None | L637→L638 (Đúng) | Pass |
| V2-151-WB-03 | P3 | `test_c2_content_object_with_url_and_without_url` | al = SimpleNamespace(content_object=object()) | assert log_mod.default_activitylog_object_link(None, al) == 'Session <a href="/s/1">Title</a>'; assert log_mod.default_activitylog_object_link(None, al) == 'Plain' | L637→L639 (Sai); L641→L642 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_151_default_activitylog_object_link.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_151_default_activitylog_object_link.py
# V2-151 (default_activitylog_object_link) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common import log as log_mod

pytestmark = pytest.mark.unit


def test_c2_no_content_object():
    # L637->L638 (Đúng)
    assert log_mod.default_activitylog_object_link(None, SimpleNamespace(content_object=None)) is None


def test_c2_content_object_with_url_and_without_url(monkeypatch):
    # L637->L639 (Sai), L641->L642 (Đúng) - cả nhánh url truthy và url falsy
    al = SimpleNamespace(content_object=object())

    monkeypatch.setattr(log_mod, "activitylog_object_parts", lambda _: ("Session", "/s/1", "Title"))
    assert log_mod.default_activitylog_object_link(None, al) == 'Session <a href="/s/1">Title</a>'

    monkeypatch.setattr(log_mod, "activitylog_object_parts", lambda _: ("", "", "Plain"))
    assert log_mod.default_activitylog_object_link(None, al) == "Plain"


def test_c2_content_object_empty_text_and_whitespace_link(monkeypatch):
    # L637->L639 (Sai), L641->thoát hàm (Sai)
    al = SimpleNamespace(content_object=object())
    monkeypatch.setattr(log_mod, "activitylog_object_parts", lambda _: ("", None, "  \t "))
    assert log_mod.default_activitylog_object_link(None, al) is None
```
