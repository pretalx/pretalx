"""V2-052 (Command.build_event) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `User.objects.filter(is_administrator=True)`, `self.fake.random_int(min=2, max=5)` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-052 (Command.build_event) — Bộ test Hộp đen: Biên & Cận biên
import contextlib
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.common.management.commands import create_test_event as cmd_module
from pretalx.common.management.commands.create_test_event import Command

pytestmark = pytest.mark.unit


def _setup_env(monkeypatch, admins, track_count=2):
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
            hex_color=lambda: "#abcdef",
            random_int=lambda min=2, max=5: track_count,
        ),
        stdout=SimpleNamespace(write=lambda msg: None),
        style=SimpleNamespace(ERROR=lambda msg: msg),
        build_room=lambda: None,
    )
    return cmd, tracks


def test_V2_052_BB_06_admins_0(monkeypatch):
    cmd, _ = _setup_env(monkeypatch, admins=[])
    assert Command.build_event(cmd, "cfp", "s0") is None


def test_V2_052_BB_07_admins_1(monkeypatch):
    cmd, _ = _setup_env(monkeypatch, admins=[object()], track_count=2)
    assert Command.build_event(cmd, "cfp", "s1") is not None


@pytest.mark.parametrize("count", [2, 3, 4, 5])
def test_V2_052_BB_08_to_11_track_count_boundaries(monkeypatch, count):
    cmd, tracks = _setup_env(monkeypatch, admins=[object()], track_count=count)
    ev = Command.build_event(cmd, "cfp", f"t{count}")
    assert ev is not None
    assert len(tracks) == count
