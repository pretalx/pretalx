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


def test_copy_event_data_copies_all_relations_and_skips_attributes(monkeypatch):
    signal_calls = []
    init_calls = []
    monkeypatch.setattr(
        event_domain, "event_copy_data", SimpleNamespace(send=lambda **kw: signal_calls.append(kw))
    )
    monkeypatch.setattr(event_domain, "initialise_event", lambda ev: init_calls.append(ev))

    src_default_type = _make_record(pk=10)
    src_other_type = _make_record(pk=11)
    target_old_default = _make_record(pk=99)

    src_track = _make_record(pk=20)
    src_tag = _make_record(pk=30)
    src_avail = _make_record(
        pk=40,
        start=dt.datetime(2025, 1, 1, 9, 0),
        end=dt.datetime(2025, 1, 1, 17, 0),
    )
    src_room = _make_record(pk=41, availabilities=_DummyQS([src_avail]))
    src_opt = _make_record(pk=50)
    src_question = _make_record(
        pk=51,
        options=_DummyQS([src_opt]),
        tracks=_DummyM2M([20]),
        submission_types=_DummyM2M([10]),
    )
    src_info = _make_record(
        pk=60,
        limit_tracks=_DummyM2M([20]),
        limit_types=_DummyM2M([10]),
    )
    src_rp_with_dates = _make_record(
        pk=70,
        is_active=True,
        start=dt.datetime(2025, 1, 1, 8, 0),
        end=dt.datetime(2025, 1, 2, 8, 0),
    )
    src_rp_without_dates = _make_record(pk=71, is_active=True, start=None, end=None)
    src_score = _make_record(pk=80)
    src_score_cat = _make_record(
        pk=81,
        scores=_DummyQS([src_score]),
        limit_tracks=_DummyM2M([20]),
    )
    src_file_sett = _make_record(pk=90, value="file://logo.png")
    src_text_sett = _make_record(pk=91, value="plain")
    src_pref = _make_record(pk=92)

    flushed = []
    cfp_copied = []

    source = SimpleNamespace(
        slug="src",
        date_from=dt.date(2025, 1, 1),
        locale="en",
        locales="en",
        primary_color="#111111",
        timezone="UTC",
        email="src@example.com",
        plugins="[]",
        feature_flags={},
        display_settings={},
        review_settings={},
        mail_settings={},
        attendee_signup_settings={},
        content_locales="en",
        landing_page_text="",
        featured_sessions_text="",
        extra_links=_DummyQS([_make_record(pk=1)]),
        mail_templates=_DummyQS([_make_record(pk=2)]),
        submission_types=_DummyQS([src_default_type, src_other_type]),
        cfp=SimpleNamespace(default_type=src_default_type),
        tracks=_DummyQS([src_track]),
        tags=_DummyQS([src_tag]),
        rooms=_DummyQS([src_room]),
        questions=_DummyQS([src_question]),
        information=_DummyQS([src_info]),
        review_phases=_DummyQS([src_rp_with_dates, src_rp_without_dates]),
        score_categories=_DummyQS([src_score_cat]),
        settings=SimpleNamespace(_objects=_DummyQS([src_file_sett, src_text_sett])),
        user_preferences=_DummyQS([src_pref]),
    )

    target_cfp = _make_record(
        default_type=target_old_default,
        default_type_id=target_old_default.pk,
        copy_data_from=lambda src_cfp, skip_attributes=None: cfp_copied.append(
            (src_cfp, skip_attributes)
        ),
    )
    target = _make_record(
        date_from=dt.date(2025, 1, 3),
        locale="de",
        locales="de",
        primary_color="#000000",
        timezone="UTC",
        email="",
        plugins="",
        feature_flags={},
        display_settings={},
        review_settings={},
        mail_settings={},
        attendee_signup_settings={},
        content_locales="de",
        landing_page_text="",
        featured_sessions_text="",
        mail_templates=_DummyQS(),
        submission_types=_DummyQS(),
        cfp=target_cfp,
        rooms=_DummyQS(exists_value=False),
        review_phases=_DummyQS(),
        score_categories=_DummyQS(),
        settings=SimpleNamespace(flush=lambda: flushed.append(True)),
    )
    team = SimpleNamespace(
        limit_events=_DummyM2M(),
        limit_tracks=_DummyM2M([20, 999]),
    )

    event_domain.copy_event_data(
        target,
        source,
        skip_attributes=["locale"],
        teams=[team],
    )

    assert target.locale == "de"
    assert target.primary_color == "#111111"
    assert target_cfp.default_type is src_default_type
    assert len(target_old_default.deleted) == 1
    assert team.limit_events.added == [target]
    assert team.limit_tracks.added == [src_track]
    assert src_avail.start == dt.datetime(2025, 1, 3, 9, 0)
    assert src_rp_with_dates.is_active is False
    assert src_rp_with_dates.start == dt.datetime(2025, 1, 3, 8, 0)
    assert src_rp_without_dates.start is None
    assert src_file_sett.saved == []
    assert len(src_text_sett.saved) == 1
    assert flushed == [True]
    assert cfp_copied == [(source.cfp, ["locale"])]
    assert len(signal_calls) == 1
    assert init_calls == [target]


def test_copy_event_data_without_skip_attributes_and_with_existing_rooms(monkeypatch):
    monkeypatch.setattr(
        event_domain, "event_copy_data", SimpleNamespace(send=lambda **kw: None)
    )
    monkeypatch.setattr(event_domain, "initialise_event", lambda ev: None)

    room = _make_record(pk=1)
    source = SimpleNamespace(
        slug="src",
        date_from=dt.date(2025, 1, 1),
        locale="en",
        locales="en",
        primary_color="#111111",
        timezone="UTC",
        email="src@example.com",
        plugins="[]",
        feature_flags={},
        display_settings={},
        review_settings={},
        mail_settings={},
        attendee_signup_settings={},
        content_locales="en",
        landing_page_text="",
        featured_sessions_text="",
        extra_links=_DummyQS(),
        mail_templates=_DummyQS(),
        submission_types=_DummyQS(),
        cfp=SimpleNamespace(default_type=None),
        tracks=_DummyQS(),
        tags=_DummyQS(),
        rooms=_DummyQS([room]),
        questions=_DummyQS(),
        information=_DummyQS(),
        review_phases=_DummyQS(),
        score_categories=_DummyQS(),
        settings=SimpleNamespace(_objects=_DummyQS()),
        user_preferences=_DummyQS(),
    )
    target = _make_record(
        date_from=dt.date(2025, 1, 1),
        mail_templates=_DummyQS(),
        submission_types=_DummyQS(),
        cfp=SimpleNamespace(default_type_id=1, copy_data_from=lambda *a, **kw: None),
        rooms=_DummyQS(exists_value=True),
        review_phases=_DummyQS(),
        score_categories=_DummyQS(),
        settings=SimpleNamespace(flush=lambda: None),
    )

    event_domain.copy_event_data(target, source)

    assert target.locale == "en"
    assert room.saved == []


def test_apply_date_edit_returns_early_when_no_scheduled_talks():
    event = SimpleNamespace(
        wip_schedule=SimpleNamespace(talks=_DummyQS(exists_value=False))
    )
    old_event = SimpleNamespace(date_from=dt.date(2025, 1, 1), date_to=dt.date(2025, 1, 3))

    assert event_domain.apply_date_edit(event, old_event) is None


def test_apply_date_edit_moves_slots_and_deschedules_when_shortened(monkeypatch):
    moved = []
    monkeypatch.setattr(
        event_domain, "_move_slots", lambda ev, delta: moved.append((ev, delta))
    )
    avail_qs = _DummyQS()
    monkeypatch.setattr(
        event_domain,
        "Availability",
        SimpleNamespace(objects=_DummyQS() if False else SimpleNamespace(filter=lambda *a, **kw: avail_qs)),
    )
    talks_qs = _DummyQS(exists_value=True)
    event = SimpleNamespace(
        date_from=dt.date(2025, 1, 2),
        date_to=dt.date(2025, 1, 3),
        wip_schedule=SimpleNamespace(talks=talks_qs),
    )
    old_event = SimpleNamespace(
        date_from=dt.date(2025, 1, 1),
        date_to=dt.date(2025, 1, 4),
    )

    event_domain.apply_date_edit(event, old_event)

    assert moved == [(event, dt.timedelta(days=1))]
    assert talks_qs.update_calls == [{"start": None, "end": None, "room": None}]
    assert avail_qs.deleted is True


def test_apply_date_edit_extends_without_moving_or_deleting(monkeypatch):
    moved = []
    monkeypatch.setattr(
        event_domain, "_move_slots", lambda ev, delta: moved.append((ev, delta))
    )
    talks_qs = _DummyQS(exists_value=True)
    event = SimpleNamespace(
        date_from=dt.date(2025, 1, 1),
        date_to=dt.date(2025, 1, 5),
        wip_schedule=SimpleNamespace(talks=talks_qs),
    )
    old_event = SimpleNamespace(
        date_from=dt.date(2025, 1, 1),
        date_to=dt.date(2025, 1, 3),
    )

    event_domain.apply_date_edit(event, old_event)

    assert moved == []
    assert talks_qs.update_calls == []
