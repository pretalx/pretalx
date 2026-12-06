# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-174` (`SpeakerTable.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 265–272)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_174_SpeakerTable___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-174-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT` | L267→L268 (Đúng); L271→L272 (Đúng) |
| P2 | V2-174-WB-02 | `START → 1 → 3 → EXIT` | L267→L269 (Sai); L271→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-174-WB-01 | P1 | `test_c2_branch_perm_none_and_no_update_perm` | perm_calls = _setup_super(monkeypatch, exclude=('c1',), sensitive=('s1', 's2'), has_updat…; t = SpeakerTable() | assert perm_calls == ['mark_arrived']; assert t.has_arrived_permission is True; assert t.exclude == ['c1', 's1', 's2'] | L267→L268 (Đúng); L271→L272 (Đúng) | Pass |
| V2-174-WB-02 | P2 | `test_c2_branch_perm_given_and_has_update_perm` | perm_calls = _setup_super(monkeypatch, exclude=('c1',), sensitive=('s1',), has_update=Tru…; t = SpeakerTable(has_arrived_permission=False) | assert perm_calls == []; assert t.has_arrived_permission is False; assert t.exclude == ['c1'] | L267→L269 (Sai); L271→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_174_SpeakerTable___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_174_SpeakerTable___init.py
# V2-174 (SpeakerTable.__init__) — Bộ test Hộp trắng (C2)
import pytest
from pretalx.orga.tables.speaker import SpeakerTable

pytestmark = pytest.mark.unit


def _setup_super(monkeypatch, *, exclude, sensitive, has_update, perm_return):
    perm_calls = []

    def fake_super_init(self, *args, **kwargs):
        self.exclude = exclude
        self.sensitive_columns = sensitive
        self.has_update_permission = has_update
        self.has_event_permission = lambda name: perm_calls.append(name) or perm_return

    monkeypatch.setattr(SpeakerTable.__mro__[1], "__init__", fake_super_init, raising=False)
    return perm_calls


def test_c2_branch_perm_none_and_no_update_perm(monkeypatch):
    # Phủ nhánh 1: L267->L268 (has_arrived_permission is None Đúng)
    # và nhánh 3: L271->L272 (not self.has_update_permission Đúng)
    perm_calls = _setup_super(
        monkeypatch, exclude=("c1",), sensitive=("s1", "s2"), has_update=False, perm_return=True
    )
    t = SpeakerTable()
    assert perm_calls == ["mark_arrived"]
    assert t.has_arrived_permission is True
    assert t.exclude == ["c1", "s1", "s2"]


def test_c2_branch_perm_given_and_has_update_perm(monkeypatch):
    # Phủ nhánh 2: L267->L269 (has_arrived_permission is None Sai)
    # và nhánh 4: L271->thoát hàm (not self.has_update_permission Sai)
    perm_calls = _setup_super(
        monkeypatch, exclude=("c1",), sensitive=("s1",), has_update=True, perm_return=False
    )
    t = SpeakerTable(has_arrived_permission=False)
    assert perm_calls == []
    assert t.has_arrived_permission is False
    assert t.exclude == ["c1"]
```
