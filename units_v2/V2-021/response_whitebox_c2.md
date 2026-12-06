# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-021` (`post_create_event`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/domain/event.py` (dòng 54–84)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_021_post_create_event.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 21`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-021-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 5 → 8 → 9 → 10 → 11 → 12 → 13 → EXIT ; START → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 5 → 8 → 9 → 10 → 11 → 12 → 13 → EXIT` | L55→L56 (Đúng); L59→L60 (Đúng); L61→L62 (lặp); L61→L65 (thoát vòng lặp); L62→L61 (Sai); L62→L63 (Đúng); L65→L66 (Đúng); L68→L69 (Đúng); L77→L78 (Đúng) |
| P2 | V2-021-WB-02 | `START → 1 → 3 → 4 → 5 → 6 → 5 → 8 → 10 → 12 → EXIT ; START → 1 → 3 → 10 → 12 → EXIT` | L55→L59 (Sai); L59→L60 (Đúng); L59→L68 (Sai); L61→L62 (lặp); L61→L65 (thoát vòng lặp); L62→L61 (Sai); L65→L68 (Sai); L68→L71 (Sai); L77→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-021-WB-01 | P1 | `test_post_create_event_with_all_options_and_no_control_rights` | created_teams = []; processed_images = []; saved_events = [] (+5 thiết lập) | assert cfp.deadline == dt.datetime(2025, 6, 1, 12, 0, tzinfo=dt.timezone.utc); assert len(cfp.saved) == 1; assert event.display_settings == {'schedule': 'grid'} (+5 assert) | L55→L56 (Đúng); L59→L60 (Đúng); L61→L62 (lặp); L61→L65 (thoát vòng lặp); L62→L61 (Sai); L62→L63 (Đúng); L65→L66 (Đúng); L68→L69 (Đúng); L77→L78 (Đúng) | Pass |
| V2-021-WB-02 | P2 | `test_post_create_event_skips_optional_branches_and_existing_rights` | saved_events = []; event = SimpleNamespace(name='PyCon', tz=dt.timezone.utc, cfp=_make_record(deadline=None)…; user = SimpleNamespace(teams=_DummyQS(exists_value=True)) (+2 thiết lập) | assert saved_events == [] | L55→L59 (Sai); L59→L60 (Đúng); L59→L68 (Sai); L61→L62 (lặp); L61→L65 (thoát vòng lặp); L62→L61 (Sai); L65→L68 (Sai); L68→L71 (Sai); L77→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_021_post_create_event.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_021_post_create_event.py
# U140 (post_create_event) — Bộ test Hộp trắng (C2)
import datetime as dt
from types import SimpleNamespace
import pytest
from django.db import transaction
from pretalx.event.domain import event as event_domain


pytestmark = pytest.mark.unit

class _DummyQS:
    def __init__(self, items=(), exists_value=False, values=()):
        self._items = list(items)
        self._exists_value = exists_value
        self._values = list(values)
        self.filter_calls = []
        self.exclude_calls = []
        self.update_calls = []
        self.deleted = False

    def all(self):
        return self

    def __iter__(self):
        return iter(self._items)

    def visible(self):
        return list(self._items)

    def filter(self, *args, **kwargs):
        self.filter_calls.append((args, kwargs))
        return self

    def exclude(self, *args, **kwargs):
        self.exclude_calls.append((args, kwargs))
        return self

    def exists(self):
        return self._exists_value

    def values_list(self, *args, **kwargs):
        return list(self._values)

    def update(self, **kwargs):
        self.update_calls.append(kwargs)
        return 1

    def delete(self):
        self.deleted = True

class _DummyM2M:
    def __init__(self, values=()):
        self._values = list(values)
        self.added = []
        self.set_calls = []

    def add(self, *items):
        self.added.extend(items)

    def values_list(self, *args, **kwargs):
        return list(self._values)

    def set(self, items):
        self.set_calls.append(list(items))

def _make_record(**kwargs):
    saved = []
    deleted = []
    rec = SimpleNamespace(**kwargs)
    rec.saved = saved
    rec.deleted = deleted
    rec.save = lambda *a, **kw: saved.append((a, kw))
    rec.delete = lambda *a, **kw: deleted.append((a, kw))
    return rec


def test_post_create_event_with_all_options_and_no_control_rights(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: self)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: False)

    created_teams = []

    class _OrganiserTeams:
        def create(self, **kwargs):
            team = SimpleNamespace(
                **kwargs,
                members=_DummyM2M(),
                limit_events=_DummyM2M(),
            )
            created_teams.append(team)
            return team

    processed_images = []
    saved_events = []
    cfp = _make_record(deadline=None)
    event = SimpleNamespace(
        name="PyCon",
        tz=dt.timezone.utc,
        cfp=cfp,
        display_settings={},
        logo="logo.png",
        process_image=lambda field: processed_images.append(field),
        save=lambda **kw: saved_events.append(kw),
        organiser=SimpleNamespace(teams=_OrganiserTeams()),
    )
    user = SimpleNamespace(teams=_DummyQS(exists_value=False))
    deadline = dt.datetime(2025, 6, 1, 12, 0)

    event_domain.post_create_event(
        event,
        user=user,
        deadline=deadline,
        display_settings={"schedule": "grid", "empty": ""},
    )

    assert cfp.deadline == dt.datetime(2025, 6, 1, 12, 0, tzinfo=dt.timezone.utc)
    assert len(cfp.saved) == 1
    assert event.display_settings == {"schedule": "grid"}
    assert saved_events == [{"update_fields": ["display_settings"]}]
    assert processed_images == ["logo"]
    assert len(created_teams) == 1
    assert created_teams[0].members.added == [user]
    assert created_teams[0].limit_events.added == [event]


def test_post_create_event_skips_optional_branches_and_existing_rights(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: self)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: False)

    saved_events = []
    event = SimpleNamespace(
        name="PyCon",
        tz=dt.timezone.utc,
        cfp=_make_record(deadline=None),
        display_settings={},
        logo=None,
        save=lambda **kw: saved_events.append(kw),
        organiser=SimpleNamespace(teams=None),
    )
    user = SimpleNamespace(teams=_DummyQS(exists_value=True))

    event_domain.post_create_event(
        event,
        user=user,
        deadline=None,
        display_settings={"unused": False},
    )
    event_domain.post_create_event(
        event,
        user=user,
        deadline=None,
        display_settings=None,
    )

    assert saved_events == []
```
