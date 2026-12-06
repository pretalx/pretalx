# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-036` (`EventDashboardView.get_context_data`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 314–466)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_036_EventDashboardView_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 21`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-036-WB-01 | `START → 1 → 2 → 7 → 8 → 9 → 10 → 11 → 12 → 14 → EXIT` | L332→L333 (Đúng); L372→L373 (Đúng); L400→L401 (Đúng); L426→L427 (Đúng) |
| P2 | V2-036-WB-02 | `START → 1 → 3 → 4 → 7 → 9 → 11 → 13 → 14 → EXIT` | L332→L343 (Sai); L343→L344 (Đúng); L372→L400 (Sai); L400→L425 (Sai); L426→L436 (Sai) |
| P3 | V2-036-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 9 → 11 → 13 → 14 → EXIT` | L332→L343 (Sai); L343→L354 (Sai); L354→L355 (Đúng); L372→L373 (Đúng); L400→L425 (Sai); L426→L436 (Sai) |
| P4 | V2-036-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 11 → 13 → 14 → EXIT` | L332→L343 (Sai); L343→L354 (Sai); L354→L358 (Sai); L372→L373 (Đúng); L400→L425 (Sai); L426→L436 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-036-WB-01 | P1 | `test_dashboard_get_context_data_before_event_with_talks_and_speakers` | event = _make_dashboard_event(is_public=False, date_from=date(2025, 5, 10), date_to=date(…; view = _setup_dashboard_context(monkeypatch, event, datetime(2025, 5, 5, 12, 0, tzinfo=ti…; ctx = view.get_context_data() | assert ctx['activation_blockers'] == ['blocker-1']; assert ctx['attention_items'] == ['att']; assert any((t['large'] == 5 and t['priority'] == 10 for t in ctx['tiles'])) (+1 assert) | L332→L333 (Đúng); L372→L373 (Đúng); L400→L401 (Đúng); L426→L427 (Đúng) | Pass |
| V2-036-WB-02 | P2 | `test_dashboard_get_context_data_after_event_no_talks_no_submissions` | event = _make_dashboard_event(is_public=True, date_from=date(2025, 5, 10), date_to=date(2…; view = _setup_dashboard_context(monkeypatch, event, datetime(2025, 5, 15, 12, 0, tzinfo=t…; ctx = view.get_context_data() | assert ctx['activation_blockers'] == []; assert any((t['large'] == 3 and t['priority'] == 80 for t in ctx['tiles'])); assert any((t['large'] == 7 and t['priority'] == 60 for t in ctx['tiles'])) | L332→L343 (Sai); L343→L344 (Đúng); L372→L400 (Sai); L400→L425 (Sai); L426→L436 (Sai) | Pass |
| V2-036-WB-03 | P3 | `test_dashboard_get_context_data_during_event[date_from0-date_to0-True]` | Tham số (date_from, date_to, expect_running) = (date(2025, 5, 10), date(2025, 5, 12), True); event = _make_dashboard_event(is_public=True, date_from=date_from, date_to=date_to, talk_…; view = _setup_dashboard_context(mo… | assert ctx['running_day'] == 2; assert ctx['running_day_total'] == 3; assert 'running_day' not in ctx | L332→L343 (Sai); L343→L354 (Sai); L354→L355 (Đúng); L372→L373 (Đúng); L400→L425 (Sai); L426→L436 (Sai) | Pass |
| V2-036-WB-04 | P4 | `test_dashboard_get_context_data_during_event[date_from1-date_to1-False]` | Tham số (date_from, date_to, expect_running) = (date(2025, 5, 11), date(2025, 5, 11), False); event = _make_dashboard_event(is_public=True, date_from=date_from, date_to=date_to, talk_…; view = _setup_dashboard_context(m… | assert ctx['running_day'] == 2; assert ctx['running_day_total'] == 3; assert 'running_day' not in ctx | L332→L343 (Sai); L343→L354 (Sai); L354→L358 (Sai); L372→L373 (Đúng); L400→L425 (Sai); L426→L436 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_036_EventDashboardView_get_context_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_036_EventDashboardView_get_context_data.py
# U065 (EventDashboardView.get_context_data) — Bộ test Hộp trắng (C2)
from datetime import date, datetime, timezone
from types import SimpleNamespace
import pytest
from pretalx.orga.views import dashboard as dashboard_views
from pretalx.orga.views.dashboard import EventDashboardView


pytestmark = pytest.mark.unit

def _make_dashboard_event(
    *,
    is_public=True,
    cfp_open=False,
    date_from=date(2025, 5, 10),
    date_to=date(2025, 5, 12),
    talk_count=0,
    accepted_count=0,
    confirmed_count=0,
    rejected_count=0,
    submission_count=0,
    pending_count=0,
    speaker_count=0,
    sent_mails=0,
):
    def filter_submissions(**kwargs):
        if kwargs.get("pending_state__isnull") is False:
            return SimpleNamespace(count=lambda: pending_count)
        state = kwargs.get("state")
        mapping = {
            "accepted": accepted_count,
            "confirmed": confirmed_count,
            "rejected": rejected_count,
        }
        return SimpleNamespace(count=lambda: mapping.get(state, 0))

    submissions = SimpleNamespace(
        filter=filter_submissions,
        count=lambda: submission_count,
    )
    return SimpleNamespace(
        is_public=is_public,
        date_from=date_from,
        date_to=date_to,
        cfp=SimpleNamespace(
            is_open=cfp_open,
            urls=SimpleNamespace(tracks="/cfp/tracks/", types="/cfp/types/"),
        ),
        orga_urls=SimpleNamespace(
            reviews="/orga/reviews/",
            submissions="/orga/submissions/",
            outbox="/orga/outbox/",
            speakers="/orga/speakers/",
            sent_mails="/orga/sent/",
        ),
        talks=SimpleNamespace(count=lambda: talk_count),
        submissions=submissions,
        speakers=SimpleNamespace(count=lambda: speaker_count),
        queued_mails=SimpleNamespace(
            filter=lambda **kwargs: SimpleNamespace(count=lambda: sent_mails)
        ),
    )

def _setup_dashboard_context(monkeypatch, event, today_dt, can_change_settings=True):
    monkeypatch.setattr(
        EventDashboardView.__mro__[1],
        "get_context_data",
        lambda self, **kwargs: {},
    )
    monkeypatch.setattr(dashboard_views, "now", lambda: today_dt)
    monkeypatch.setattr(
        dashboard_views,
        "submitters_for_event",
        lambda ev, include_bare=True: SimpleNamespace(count=lambda: 7),
    )
    monkeypatch.setattr(
        dashboard_views,
        "activation_blockers",
        lambda ev, check=True, request=None: (["blocker-1"], None),
    )

    view = EventDashboardView()
    view.request = SimpleNamespace(
        event=event,
        user=SimpleNamespace(
            has_perm=lambda perm, ev: can_change_settings
            if perm == "event.update_event"
            else False
        ),
    )
    monkeypatch.setattr(view, "get_cfp_tiles", lambda _now, can_change_submissions: [])
    monkeypatch.setattr(view, "get_review_tiles", lambda: [])
    monkeypatch.setattr(view, "get_plugin_tiles", lambda: [])
    monkeypatch.setattr(view, "get_attention_items", lambda c, counts: ["att"])
    return view


def test_dashboard_get_context_data_before_event_with_talks_and_speakers(monkeypatch):
    event = _make_dashboard_event(
        is_public=False,
        date_from=date(2025, 5, 10),
        date_to=date(2025, 5, 12),
        talk_count=5,
        accepted_count=2,
        confirmed_count=3,
        rejected_count=1,
        submission_count=10,
        pending_count=1,
        speaker_count=4,
        sent_mails=6,
    )
    view = _setup_dashboard_context(
        monkeypatch, event, datetime(2025, 5, 5, 12, 0, tzinfo=timezone.utc)
    )

    ctx = view.get_context_data()

    assert ctx["activation_blockers"] == ["blocker-1"]
    assert ctx["attention_items"] == ["att"]
    assert any(t["large"] == 5 and t["priority"] == 10 for t in ctx["tiles"])
    assert any(t["large"] == 4 and t["priority"] == 56 for t in ctx["tiles"])


def test_dashboard_get_context_data_after_event_no_talks_no_submissions(monkeypatch):
    event = _make_dashboard_event(
        is_public=True,
        date_from=date(2025, 5, 10),
        date_to=date(2025, 5, 12),
        talk_count=0,
        accepted_count=0,
        submission_count=0,
        speaker_count=0,
    )
    view = _setup_dashboard_context(
        monkeypatch,
        event,
        datetime(2025, 5, 15, 12, 0, tzinfo=timezone.utc),
        can_change_settings=False,
    )

    ctx = view.get_context_data()

    assert ctx["activation_blockers"] == []
    assert any(t["large"] == 3 and t["priority"] == 80 for t in ctx["tiles"])
    assert any(t["large"] == 7 and t["priority"] == 60 for t in ctx["tiles"])


@pytest.mark.parametrize(
    ("date_from", "date_to", "expect_running"),
    (
        (date(2025, 5, 10), date(2025, 5, 12), True),
        (date(2025, 5, 11), date(2025, 5, 11), False),
    ),
)
def test_dashboard_get_context_data_during_event(
    monkeypatch, date_from, date_to, expect_running
):
    event = _make_dashboard_event(
        is_public=True,
        date_from=date_from,
        date_to=date_to,
        talk_count=2,
        accepted_count=0,
    )
    view = _setup_dashboard_context(
        monkeypatch,
        event,
        datetime(2025, 5, 11, 12, 0, tzinfo=timezone.utc),
    )

    ctx = view.get_context_data()

    if expect_running:
        assert ctx["running_day"] == 2
        assert ctx["running_day_total"] == 3
    else:
        assert "running_day" not in ctx
```
