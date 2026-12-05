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


@pytest.mark.parametrize(
    ("blocker", "expected_url_suffix"),
    (
        ("track", "/cfp/tracks/"),
        ("type", "/cfp/types/"),
    ),
)
def test_get_attention_items_all_branches_active(monkeypatch, blocker, expected_url_suffix):
    event = _make_dashboard_event(is_public=False, cfp_open=True)
    monkeypatch.setattr(dashboard_views, "access_code_blocker", lambda ev: blocker)
    monkeypatch.setattr(
        dashboard_views,
        "outbox_mails",
        lambda ev: SimpleNamespace(count=lambda: 3),
    )

    view = EventDashboardView()
    view.request = SimpleNamespace(
        event=event,
        user=SimpleNamespace(has_perm=lambda perm, ev: True),
    )
    view.__dict__["reviews_missing"] = 2

    items = view.get_attention_items(
        can_change_settings=True, counts={"pending": 1, "accepted": 4}
    )

    assert items[0] == {"type": "live"}
    assert items[1]["url"] == expected_url_suffix
    assert items[2]["count"] == 2
    assert items[3]["count"] == 1
    assert items[4]["count"] == 4
    assert items[5]["count"] == 3


def test_get_attention_items_empty_when_all_clear(monkeypatch):
    event = _make_dashboard_event(is_public=True, cfp_open=False)
    monkeypatch.setattr(
        dashboard_views,
        "outbox_mails",
        lambda ev: SimpleNamespace(count=lambda: 0),
    )

    view = EventDashboardView()
    view.request = SimpleNamespace(
        event=event,
        user=SimpleNamespace(has_perm=lambda perm, ev: True),
    )
    view.__dict__["reviews_missing"] = 0

    items = view.get_attention_items(
        can_change_settings=False, counts={"pending": 0, "accepted": 0}
    )

    assert items == []


def test_get_attention_items_skips_outbox_without_permission(monkeypatch):
    event = _make_dashboard_event(is_public=True, cfp_open=False)
    view = EventDashboardView()
    view.request = SimpleNamespace(
        event=event,
        user=SimpleNamespace(has_perm=lambda perm, ev: False),
    )
    view.__dict__["reviews_missing"] = 0

    items = view.get_attention_items(
        can_change_settings=False, counts={"pending": 0, "accepted": 0}
    )

    assert items == []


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
