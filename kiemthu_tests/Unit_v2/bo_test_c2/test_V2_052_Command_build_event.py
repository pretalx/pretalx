# V2-052 (Command.build_event) — Bộ test Hộp trắng (C2)
import contextlib
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.common.management.commands import create_test_event as cmd_module
from pretalx.common.management.commands.create_test_event import Command

pytestmark = pytest.mark.unit


def _setup_c2(monkeypatch, admins, track_count=2):
    fixed_now = dt.datetime(2026, 6, 15, 12, 0, tzinfo=dt.timezone.utc)
    tracks = []
    monkeypatch.setattr(
        cmd_module, "User", SimpleNamespace(objects=SimpleNamespace(filter=lambda **kw: admins))
    )
    monkeypatch.setattr(cmd_module, "now", lambda: fixed_now)
    monkeypatch.setattr(cmd_module, "scopes_disabled", contextlib.nullcontext)
    monkeypatch.setattr(cmd_module, "scope", lambda **kw: contextlib.nullcontext())
    monkeypatch.setattr(
        cmd_module,
        "create_organiser_with_team",
        lambda **kw: (
            SimpleNamespace(slug=kw["slug"]),
            SimpleNamespace(limit_events=SimpleNamespace(add=lambda e: None)),
        ),
    )
    monkeypatch.setattr(
        cmd_module,
        "create_event",
        lambda **kw: SimpleNamespace(
            slug=kw["slug"],
            date_from=kw["date_from"],
            display_settings={},
            save=lambda: None,
            tracks=SimpleNamespace(all=lambda: list(tracks)),
            cfp=SimpleNamespace(headline="", text="", deadline=None, save=lambda: None),
            datetime_from=dt.datetime.combine(kw["date_from"], dt.time(), tzinfo=dt.timezone.utc),
            settings=SimpleNamespace(review_max_score=None),
        ),
    )
    monkeypatch.setattr(
        cmd_module,
        "SubmissionType",
        SimpleNamespace(objects=SimpleNamespace(create=lambda **kw: None)),
    )
    monkeypatch.setattr(
        cmd_module,
        "Track",
        SimpleNamespace(
            objects=SimpleNamespace(create=lambda **kw: tracks.append(SimpleNamespace(**kw)))
        ),
    )
    cmd = SimpleNamespace(
        fake=SimpleNamespace(
            bs=lambda: "bs",
            catch_phrase=lambda: "Catch Phrase",
            user_name=lambda: "user",
            hex_color=lambda: "#112233",
            random_int=lambda min=2, max=5: track_count,
        ),
        stdout=SimpleNamespace(write=lambda msg: None),
        style=SimpleNamespace(ERROR=lambda msg: msg),
        build_room=lambda: None,
    )
    return cmd, tracks


def test_c2_no_admins_branch(monkeypatch):
    # L56->L57 (True)
    cmd, _ = _setup_c2(monkeypatch, admins=[])
    assert Command.build_event(cmd, "cfp", "s") is None


@pytest.mark.parametrize(
    ("stage", "expected_date", "track_count"),
    [
        ("cfp", dt.date(2026, 7, 20), 0),       # L56->L63, L67->L68, L106->L112 (0 iter)
        ("review", dt.date(2026, 7, 10), 1),    # L67->L69, L69->L70, L106->L107 (1 iter)
        ("over", dt.date(2026, 6, 5), 2),       # L69->L71, L71->L72, L106->L107 (2 iters)
        ("schedule", dt.date(2026, 6, 14), 2),  # L71->L73 (default case)
    ],
)
def test_c2_all_stages_and_track_loops(monkeypatch, stage, expected_date, track_count):
    cmd, tracks = _setup_c2(monkeypatch, admins=[object()], track_count=track_count)
    ev = Command.build_event(cmd, stage, "demo")
    assert ev.date_from == expected_date
    assert len(tracks) == track_count
