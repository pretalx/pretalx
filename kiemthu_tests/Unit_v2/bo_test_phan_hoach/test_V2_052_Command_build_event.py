"""V2-052 (Command.build_event) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `User.objects.filter(is_administrator=True)`, `self.fake.random_int(min=2, max=5)`, `end_stage`, `slug` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-052 (Command.build_event) — Bộ test Hộp đen: Phân hoạch
import contextlib
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.common.management.commands import create_test_event as cmd_module
from pretalx.common.management.commands.create_test_event import Command

pytestmark = pytest.mark.unit


def _setup_env(monkeypatch, admins, debug=True, track_count=2):
    fixed_now = dt.datetime(2026, 6, 15, 12, 0, tzinfo=dt.timezone.utc)
    state = {"org_kwargs": None, "event_kwargs": None, "tracks": [], "rooms": 0, "stdout": []}

    monkeypatch.setattr(
        cmd_module, "User", SimpleNamespace(objects=SimpleNamespace(filter=lambda **kw: admins))
    )
    monkeypatch.setattr(cmd_module, "now", lambda: fixed_now)
    monkeypatch.setattr(cmd_module, "scopes_disabled", contextlib.nullcontext)
    monkeypatch.setattr(cmd_module, "scope", lambda **kw: contextlib.nullcontext())
    monkeypatch.setattr(cmd_module.settings, "DEBUG", debug)

    def _create_org(**kw):
        state["org_kwargs"] = kw
        team = SimpleNamespace(limit_events=SimpleNamespace(add=lambda ev: None))
        return SimpleNamespace(slug=kw["slug"]), team

    def _create_event(**kw):
        state["event_kwargs"] = kw
        cfp = SimpleNamespace(headline="", text="", deadline=None, save=lambda: None)
        return SimpleNamespace(
            slug=kw["slug"],
            date_from=kw["date_from"],
            date_to=kw["date_to"],
            primary_color=kw["primary_color"],
            display_settings={},
            save=lambda: None,
            tracks=SimpleNamespace(all=lambda: list(state["tracks"])),
            cfp=cfp,
            datetime_from=dt.datetime.combine(kw["date_from"], dt.time(), tzinfo=dt.timezone.utc),
            settings=SimpleNamespace(review_max_score=None),
        )

    monkeypatch.setattr(cmd_module, "create_organiser_with_team", _create_org)
    monkeypatch.setattr(cmd_module, "create_event", _create_event)
    monkeypatch.setattr(
        cmd_module,
        "SubmissionType",
        SimpleNamespace(objects=SimpleNamespace(create=lambda **kw: SimpleNamespace(**kw))),
    )
    monkeypatch.setattr(
        cmd_module,
        "Track",
        SimpleNamespace(
            objects=SimpleNamespace(
                create=lambda **kw: state["tracks"].append(SimpleNamespace(**kw))
            )
        ),
    )

    fake = SimpleNamespace(
        bs=lambda: "synergize platforms",
        catch_phrase=lambda: "Robust Solutions",
        user_name=lambda: "tester",
        hex_color=lambda: "#123456",
        random_int=lambda min=2, max=5: track_count,
    )
    cmd = SimpleNamespace(
        fake=fake,
        stdout=SimpleNamespace(write=lambda msg: state["stdout"].append(msg)),
        style=SimpleNamespace(ERROR=lambda msg: f"ERR:{msg}"),
        build_room=lambda: state.__setitem__("rooms", state["rooms"] + 1),
    )
    return cmd, state


def test_V2_052_BB_01_no_administrators_returns_none(monkeypatch):
    cmd, state = _setup_env(monkeypatch, admins=[])
    assert Command.build_event(cmd, "cfp", "demo") is None
    assert any("init" in m for m in state["stdout"])


def test_V2_052_BB_02_stage_cfp_debug_true(monkeypatch):
    cmd, state = _setup_env(monkeypatch, admins=[object()], debug=True, track_count=2)
    ev = Command.build_event(cmd, "cfp", "demo")
    assert ev.date_from == dt.date(2026, 7, 20)
    assert ev.date_to == dt.date(2026, 7, 22)
    assert ev.cfp.headline == "DemoCon submissions are open!"
    assert ev.primary_color is None
    assert state["rooms"] == 2


def test_V2_052_BB_03_stage_review_debug_false(monkeypatch):
    cmd, _ = _setup_env(monkeypatch, admins=[object()], debug=False, track_count=2)
    ev = Command.build_event(cmd, "review", "rev")
    assert ev.date_from == dt.date(2026, 7, 10)
    assert ev.cfp.headline == "DemoCon submissions are closed!"
    assert ev.primary_color == "#123456"


def test_V2_052_BB_04_stage_over(monkeypatch):
    cmd, _ = _setup_env(monkeypatch, admins=[object()])
    ev = Command.build_event(cmd, "over", "old")
    assert ev.date_from == dt.date(2026, 6, 5)
    assert "closed" in ev.cfp.headline


def test_V2_052_BB_05_stage_schedule_default(monkeypatch):
    cmd, state = _setup_env(monkeypatch, admins=[object()])
    ev = Command.build_event(cmd, "schedule", "sch")
    assert ev.date_from == dt.date(2026, 6, 14)
    assert state["org_kwargs"]["slug"] == "schorg"
    assert "closed" in ev.cfp.headline
