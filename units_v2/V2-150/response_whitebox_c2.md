# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-150` (`default_activitylog_display`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/log.py` (dòng 474–484)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_150_default_activitylog_display.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-150-WB-01 | `START → 1 → 2 → 3 → EXIT` | L475→L476 (Đúng); L479→L482 (Đúng) |
| P2 | V2-150-WB-02 | `START → 1 → 2 → 4 → EXIT` | L475→L476 (Đúng); L479→L483 (Sai) |
| P3 | V2-150-WB-03 | `START → 1 → 4 → EXIT` | L475→L483 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-150-WB-01 | P1 | `test_c2_template_found_and_data_matches` | _patch_tables(monkeypatch, templates={'t.ok': 'Hello {who}'}); al = SimpleNamespace(action_type='t.ok', data={'who': 'World'}) | assert log_mod.default_activitylog_display(None, al) == 'Hello World' | L475→L476 (Đúng); L479→L482 (Đúng) | Pass |
| V2-150-WB-02 | P2 | `test_c2_template_found_but_data_invalid_or_missing_keys` | _patch_tables(monkeypatch, templates={'t.ok': 'Hello {who}'}, names={'t.ok': 'Static fall… | assert log_mod.default_activitylog_display(None, SimpleNamespace(action_type='t.ok', data={})) == 'Static fal…; assert log_mod.default_activitylog_display(None, SimpleNamespace(action_type='t.ok', data=['not-dict'])) ==… | L475→L476 (Đúng); L479→L483 (Sai) | Pass |
| V2-150-WB-03 | P3 | `test_c2_template_not_found_alias_and_missing` | _patch_tables(monkeypatch, aliases={'old': 'new'}, names={'new': 'Mapped'}) | assert log_mod.default_activitylog_display(None, SimpleNamespace(action_type='old', data=None)) == 'Mapped'; assert log_mod.default_activitylog_display(None, SimpleNamespace(action_type='missing', data=None)) is None | L475→L483 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_150_default_activitylog_display.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_150_default_activitylog_display.py
# V2-150 (default_activitylog_display) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common import log as log_mod

pytestmark = pytest.mark.unit


def _patch_tables(monkeypatch, templates=None, aliases=None, names=None):
    monkeypatch.setattr(log_mod, "TEMPLATE_LOG_NAMES", templates or {})
    monkeypatch.setattr(log_mod, "LOG_ALIASES", aliases or {})
    monkeypatch.setattr(log_mod, "LOG_NAMES", names or {})


def test_c2_template_found_and_data_matches(monkeypatch):
    # L475->L476 (Đúng), L479->L482 (Đúng)
    _patch_tables(monkeypatch, templates={"t.ok": "Hello {who}"})
    al = SimpleNamespace(action_type="t.ok", data={"who": "World"})
    assert log_mod.default_activitylog_display(None, al) == "Hello World"


def test_c2_template_found_but_data_invalid_or_missing_keys(monkeypatch):
    # L475->L476 (Đúng), L479->L483 (Sai)
    _patch_tables(
        monkeypatch,
        templates={"t.ok": "Hello {who}"},
        names={"t.ok": "Static fallback"},
    )
    assert log_mod.default_activitylog_display(None, SimpleNamespace(action_type="t.ok", data={})) == "Static fallback"
    assert log_mod.default_activitylog_display(None, SimpleNamespace(action_type="t.ok", data=["not-dict"])) == "Static fallback"


def test_c2_template_not_found_alias_and_missing(monkeypatch):
    # L475->L483 (Sai)
    _patch_tables(
        monkeypatch,
        aliases={"old": "new"},
        names={"new": "Mapped"},
    )
    assert log_mod.default_activitylog_display(None, SimpleNamespace(action_type="old", data=None)) == "Mapped"
    assert log_mod.default_activitylog_display(None, SimpleNamespace(action_type="missing", data=None)) is None
```
