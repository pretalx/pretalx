# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-027` (`compute_signup_warnings`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/schedule/domain/warnings.py` (dòng 353–449)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_027_compute_signup_warnings.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 23`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-027-WB-01 | `START → 1 → 2 → 4 → 5 → 10 → 15 → EXIT` | L377→L381 (thoát vòng lặp); L396→L424 (thoát vòng lặp); L425→L449 (Sai) |
| P2 | V2-027-WB-02 | `START → 1 → 2 → 3 → 2 → 4 → 5 → 6 → 7 → 8 → 5 → 10 → 11 → 12 → 13 → 14 → 13 → 15 → EXIT ; START → 1 → 2 → 4 → 5 → 6 → 8 → 9 → 5 → 10 → 11 → 12 → 13 → 14 → 13 → 15 → EXIT` | L377→L378 (lặp); L377→L381 (thoát vòng lặp); L396→L397 (lặp); L396→L424 (thoát vòng lặp); L404→L405 (Đúng); L404→L415 (Sai); L415→L396 (Sai); L415→L416 (Đúng); L425→L426 (Đúng); L438→L439 (Đúng); L442→L443 (lặp); L442→L449 (thoát vòng lặp) |
| P3 | V2-027-WB-03 | `START → 1 → 2 → 4 → 5 → 10 → 11 → 15 → EXIT` | L377→L381 (thoát vòng lặp); L396→L424 (thoát vòng lặp); L425→L426 (Đúng); L438→L449 (Sai) |
| P4 | V2-027-WB-04 | `START → 1 → 2 → 4 → 5 → 10 → 11 → 12 → 13 → 15 → EXIT` | L377→L381 (thoát vòng lặp); L396→L424 (thoát vòng lặp); L425→L426 (Đúng); L438→L439 (Đúng); L442→L449 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-027-WB-01 | P1 | `test_c2_empty_loops_and_no_previous` | res = compute_signup_warnings(_make_schedule()) | assert all((v == [] for v in res.values())) | L377→L381 (thoát vòng lặp); L396→L424 (thoát vòng lặp); L425→L449 (Sai) | Pass |
| V2-027-WB-02 | P2 | `test_c2_all_loops_and_both_conditions_true_and_false` | no_cap_slot = SimpleNamespace(submission=SimpleNamespace(), room=SimpleNamespace(capacity…; slot_both_true = SimpleNamespace(submission=SimpleNamespace(attendee_signup_capacity=10),…; slot_both_false = SimpleNamespace(s… | assert len(res['signup_no_capacity']) == 1; assert len(res['signup_room_too_large']) == 1; assert len(res['signup_overfull']) == 1 (+1 assert) | L377→L378 (lặp); L377→L381 (thoát vòng lặp); L396→L397 (lặp); L396→L424 (thoát vòng lặp); L404→L405 (Đúng); L404→L415 (Sai); L415→L396 (Sai); L415→L416 (Đúng); L425→L426 (Đúng); L438→L439 (Đúng); L442→L443 (lặp); L442→L449 (thoát vòng lặp) | Pass |
| V2-027-WB-03 | P3 | `test_c2_previous_no_dropped_ids` | sched = _make_schedule(prev_ids=[1], cur_ids=[1]); res = compute_signup_warnings(sched) | assert res['signup_dropped_with_attendees'] == [] | L377→L381 (thoát vòng lặp); L396→L424 (thoát vòng lặp); L425→L426 (Đúng); L438→L449 (Sai) | Pass |
| V2-027-WB-04 | P4 | `test_c2_dropped_ids_but_empty_dropped_qs` | sched = _make_schedule(prev_ids=[1], cur_ids=[]); res = compute_signup_warnings(sched) | assert res['signup_dropped_with_attendees'] == [] | L377→L381 (thoát vòng lặp); L396→L424 (thoát vòng lặp); L425→L426 (Đúng); L438→L439 (Đúng); L442→L449 (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_027_compute_signup_warnings.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_027_compute_signup_warnings.py
# V2-027 (compute_signup_warnings) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.schedule.domain import warnings as warnings_mod
from pretalx.schedule.domain.warnings import compute_signup_warnings

pytestmark = pytest.mark.unit


class _DummyQS:
    def __init__(self, items=()):
        self._items = list(items)

    def select_related(self, *args):
        return self

    def filter(self, *args, **kwargs):
        return self

    def values_list(self, *args, **kwargs):
        return list(self._items)

    def __iter__(self):
        return iter(self._items)


@pytest.fixture(autouse=True)
def _patch_annotations(monkeypatch):
    monkeypatch.setattr(warnings_mod, "annotate_slot_requires_signup", lambda qs: qs)
    monkeypatch.setattr(warnings_mod, "annotate_slot_confirmed_signup_count", lambda qs: qs)
    monkeypatch.setattr(warnings_mod, "annotate_confirmed_signup_count", lambda qs: qs)


def _make_schedule(*, no_cap=(), scheduled=(), prev_ids=None, cur_ids=()):
    def _talks_filter(**kwargs):
        if kwargs.get("room__capacity__isnull") is True:
            return _DummyQS(no_cap)
        if kwargs.get("room__capacity__isnull") is False:
            return _DummyQS(scheduled)
        return _DummyQS(cur_ids)

    prev = SimpleNamespace(scheduled_talks=_DummyQS(prev_ids)) if prev_ids is not None else None
    return SimpleNamespace(talks=SimpleNamespace(filter=_talks_filter), previous_schedule=prev)


def test_c2_empty_loops_and_no_previous():
    """Phủ nhánh: L377->L381 (thoát), L396->L424 (thoát), L425->L449 (Sai)."""
    res = compute_signup_warnings(_make_schedule())
    assert all(v == [] for v in res.values())


def test_c2_all_loops_and_both_conditions_true_and_false(monkeypatch):
    """Phủ nhánh: L377->L378 (lặp), L396->L397 (lặp), L404->L405 (Đúng), L404->L415 (Sai),
    L415->L416 (Đúng), L415->L396 (Sai), L425->L426 (Đúng), L438->L439 (Đúng),
    L442->L443 (lặp), L442->L449 (thoát)."""
    no_cap_slot = SimpleNamespace(submission=SimpleNamespace(), room=SimpleNamespace(capacity=None))
    slot_both_true = SimpleNamespace(
        submission=SimpleNamespace(attendee_signup_capacity=10),
        room=SimpleNamespace(capacity=20),
        _annotated_confirmed_signup_count=25,
    )
    slot_both_false = SimpleNamespace(
        submission=SimpleNamespace(attendee_signup_capacity=None),
        room=SimpleNamespace(capacity=20),
        _annotated_confirmed_signup_count=15,
    )
    dropped_sub = SimpleNamespace(pk=1, _annotated_confirmed_signup_count=3)
    monkeypatch.setattr(
        warnings_mod.Submission,
        "objects",
        SimpleNamespace(filter=lambda **kw: _DummyQS([dropped_sub])),
    )
    sched = _make_schedule(
        no_cap=[no_cap_slot],
        scheduled=[slot_both_true, slot_both_false],
        prev_ids=[1, 2],
        cur_ids=[2],
    )
    res = compute_signup_warnings(sched)
    assert len(res["signup_no_capacity"]) == 1
    assert len(res["signup_room_too_large"]) == 1
    assert len(res["signup_overfull"]) == 1
    assert len(res["signup_dropped_with_attendees"]) == 1


def test_c2_previous_no_dropped_ids():
    """Phủ nhánh: L425->L426 (Đúng), L438->L449 (Sai)."""
    sched = _make_schedule(prev_ids=[1], cur_ids=[1])
    res = compute_signup_warnings(sched)
    assert res["signup_dropped_with_attendees"] == []


def test_c2_dropped_ids_but_empty_dropped_qs(monkeypatch):
    """Phủ nhánh: L438->L439 (Đúng), L442->L449 (thoát vòng lặp 0 lần)."""
    monkeypatch.setattr(
        warnings_mod.Submission,
        "objects",
        SimpleNamespace(filter=lambda **kw: _DummyQS([])),
    )
    sched = _make_schedule(prev_ids=[1], cur_ids=[])
    res = compute_signup_warnings(sched)
    assert res["signup_dropped_with_attendees"] == []
```
