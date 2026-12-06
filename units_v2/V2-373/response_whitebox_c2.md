# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-373` (`get_full_notifications`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/schedule/domain/notifications.py` (dòng 37–48)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_373_get_full_notifications.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-373-WB-01 | `START → 1 → 2 → EXIT` | L41→L42 (Đúng) |
| P2 | V2-373-WB-02 | `START → 1 → 2 → EXIT` | L41→L42 (Đúng) |
| P3 | V2-373-WB-03 | `START → 1 → 3 → EXIT` | L41→L43 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-373-WB-01 | P1 | `test_get_full_notifications_returns_empty_without_schedule_or_speaker[current_schedule1-None]` | Tham số (current_schedule, speaker) = (None, SimpleNamespace(pk=1)); event = SimpleNamespace(current_schedule=current_schedule) | assert get_full_notifications(speaker, event) == {'create': [], 'update': []} | L41→L42 (Đúng) | Pass |
| V2-373-WB-02 | P2 | `test_get_full_notifications_returns_empty_without_schedule_or_speaker[None-speaker0]` | Tham số (current_schedule, speaker) = (SimpleNamespace(scheduled_talks=None), None); event = SimpleNamespace(current_schedule=current_schedule) | assert get_full_notifications(speaker, event) == {'create': [], 'update': []} | L41→L42 (Đúng) | Pass |
| V2-373-WB-03 | P3 | `test_get_full_notifications_filters_scheduled_talks_for_speaker` | speaker = SimpleNamespace(pk=42); filtered_talks = [SimpleNamespace(pk=1)]; calls = [] (+2 thiết lập) | assert result == {'create': filtered_talks, 'update': []}; assert calls == [{'submission__speakers': speaker}] | L41→L43 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_373_get_full_notifications.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_373_get_full_notifications.py
# U302 (get_full_notifications) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.schedule.domain.notifications import get_full_notifications


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("current_schedule", "speaker"),
    (
        (None, SimpleNamespace(pk=1)),
        (SimpleNamespace(scheduled_talks=None), None),
    ),
)
def test_get_full_notifications_returns_empty_without_schedule_or_speaker(
    current_schedule, speaker
):
    event = SimpleNamespace(current_schedule=current_schedule)

    assert get_full_notifications(speaker, event) == {"create": [], "update": []}


def test_get_full_notifications_filters_scheduled_talks_for_speaker():
    speaker = SimpleNamespace(pk=42)
    filtered_talks = [SimpleNamespace(pk=1)]
    calls = []

    class _DummyTalks:
        def filter(self, **kwargs):
            calls.append(kwargs)
            return filtered_talks

    event = SimpleNamespace(
        current_schedule=SimpleNamespace(scheduled_talks=_DummyTalks())
    )

    result = get_full_notifications(speaker, event)

    assert result == {"create": filtered_talks, "update": []}
    assert calls == [{"submission__speakers": speaker}]
```
