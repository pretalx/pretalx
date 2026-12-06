# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-092` (`merged_speaker_availabilities`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/schedule/domain/availability.py` (dòng 24–53)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_092_merged_speaker_availabilities.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 16`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-092-WB-01 | `START → 1 → 2 → 3 → 2 → 4 → 5 → 6 → 7 → 5 → 11 → EXIT ; START → 1 → 2 → 4 → 5 → 6 → 8 → 9 → 5 → 11 → EXIT ; START → 1 → 2 → 4 → 5 → 6 → 8 → 10 → 5 → 11 → EXIT` | L32→L33 (lặp); L32→L35 (thoát vòng lặp); L41→L42 (lặp); L41→L53 (thoát vòng lặp); L47→L48 (Đúng); L47→L49 (Sai); L49→L50 (Đúng); L49→L52 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-092-WB-01 | P1 | `test_merged_speaker_availabilities_handles_zero_one_and_multiple_speakers` | a1 = SimpleNamespace(person_id=1, name='a1'); a2 = SimpleNamespace(person_id=2, name='a2'); a3 = SimpleNamespace(person_id=2, name='a3') (+7 thiết lập) | assert result == {10: [], 11: ['union', a1], 12: ['intersection', [a1], [a2, a3]]} | L32→L33 (lặp); L32→L35 (thoát vòng lặp); L41→L42 (lặp); L41→L53 (thoát vòng lặp); L47→L48 (Đúng); L47→L49 (Sai); L49→L50 (Đúng); L49→L52 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_092_merged_speaker_availabilities.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_092_merged_speaker_availabilities.py
# U174 (merged_speaker_availabilities) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.schedule.domain import availability as availability_domain


pytestmark = pytest.mark.unit

class _DummyQuery:
    def __init__(self, items):
        self._items = items
        self.filter_kwargs = None

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        return self

    def select_related(self, *fields):
        return self

    def with_sorted_speakers(self):
        return self

    def __iter__(self):
        return iter(self._items)

def _speaker(pk):
    return SimpleNamespace(pk=pk)

def _talk(pk, speakers):
    return SimpleNamespace(
        id=pk,
        submission=SimpleNamespace(sorted_speakers=speakers),
    )


def test_merged_speaker_availabilities_handles_zero_one_and_multiple_speakers(
    monkeypatch,
):
    a1 = SimpleNamespace(person_id=1, name="a1")
    a2 = SimpleNamespace(person_id=2, name="a2")
    a3 = SimpleNamespace(person_id=2, name="a3")
    avails_query = _DummyQuery([a1, a2, a3])

    t_none = _talk(10, [_speaker(99)])
    t_one = _talk(11, [_speaker(1), _speaker(99)])
    t_many = _talk(12, [_speaker(1), _speaker(2)])
    talks_query = _DummyQuery([t_none, t_one, t_many])

    schedule = SimpleNamespace(
        event=SimpleNamespace(valid_availabilities=avails_query),
        talks=talks_query,
    )

    monkeypatch.setattr(
        availability_domain.Availability,
        "union",
        staticmethod(lambda items: ["union", *items]),
    )
    monkeypatch.setattr(
        availability_domain.Availability,
        "intersection",
        staticmethod(lambda *sets: ["intersection", *sets]),
    )

    result = availability_domain.merged_speaker_availabilities(schedule)

    assert result == {
        10: [],
        11: ["union", a1],
        12: ["intersection", [a1], [a2, a3]],
    }
```
