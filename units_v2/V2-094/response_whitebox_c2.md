# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-094` (`ScheduleData.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/schedule/interfaces/exporters.py` (dòng 34–50)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_094_ScheduleData___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 13`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-094-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → EXIT` | L43→L44 (Đúng); L45→L46 (Đúng); L47→L48 (Đúng); L49→L50 (Đúng) |
| P2 | V2-094-WB-02 | `START → 1 → 3 → 5 → 7 → EXIT` | L43→L45 (Sai); L45→L47 (Sai); L47→L49 (Sai); L49→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-094-WB-01 | P1 | `test_c2_all_branches_true` | schedule = SimpleNamespace(pk=10); obj = ScheduleData(schedule, with_accepted=True, with_breaks=False, talks_filter={'state'… | assert stub_base_init == [schedule]; assert obj.__dict__['with_tags'] is True; assert obj.__dict__['with_accepted'] is True (+2 assert) | L43→L44 (Đúng); L45→L46 (Đúng); L47→L48 (Đúng); L49→L50 (Đúng) | Pass |
| V2-094-WB-02 | P2 | `test_c2_all_branches_false` | schedule = SimpleNamespace(pk=11); obj = ScheduleData(schedule) | assert stub_base_init == [schedule]; assert obj.__dict__ == {} | L43→L45 (Sai); L45→L47 (Sai); L47→L49 (Sai); L49→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_094_ScheduleData___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_094_ScheduleData___init.py
# V2-094 (ScheduleData.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.common.exporter import BaseExporter
from pretalx.schedule.interfaces.exporters import ScheduleData

pytestmark = pytest.mark.unit


@pytest.fixture
def stub_base_init(monkeypatch):
    calls = []
    monkeypatch.setattr(BaseExporter, "__init__", lambda self, schedule: calls.append(schedule))
    return calls


def test_c2_all_branches_true(stub_base_init):
    """Phủ nhánh L43->L44, L45->L46, L47->L48, L49->L50 (đều Đúng)."""
    schedule = SimpleNamespace(pk=10)
    obj = ScheduleData(
        schedule,
        with_accepted=True,
        with_breaks=False,
        talks_filter={"state": "accepted"},
        with_tags=True,
    )

    assert stub_base_init == [schedule]
    assert obj.__dict__["with_tags"] is True
    assert obj.__dict__["with_accepted"] is True
    assert obj.__dict__["with_breaks"] is False
    assert obj.__dict__["talks_filter"] == {"state": "accepted"}


def test_c2_all_branches_false(stub_base_init):
    """Phủ nhánh L43->L45, L45->L47, L47->L49, L49->thoát hàm (đều Sai)."""
    schedule = SimpleNamespace(pk=11)
    obj = ScheduleData(schedule)

    assert stub_base_init == [schedule]
    assert obj.__dict__ == {}
```
