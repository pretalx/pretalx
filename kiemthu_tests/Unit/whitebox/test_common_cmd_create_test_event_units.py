from datetime import datetime, timedelta, timezone
from types import SimpleNamespace

import pytest

from pretalx.common.management.commands import create_test_event as cmd_mod

pytestmark = pytest.mark.unit


def _make_command(monkeypatch, *, color_name="DarkBlue", random_digit=3):
    cmd = cmd_mod.Command()
    cmd.event = SimpleNamespace(
        cfp=SimpleNamespace(deadline=datetime(2025, 6, 1, 12, 0, tzinfo=timezone.utc)),
        submission_types=None,
    )
    cmd.fake = SimpleNamespace(
        color_name=lambda: color_name,
        random_digit=lambda: random_digit,
        random_int=lambda min, max: min,
        date_time_between_dates=lambda datetime_start, datetime_end: datetime_start,
    )
    return cmd


def test_build_room_splits_camel_case_color_and_creates_room(monkeypatch):
    created = []
    monkeypatch.setattr(
        cmd_mod.Room.objects,
        "create",
        lambda **kwargs: created.append(kwargs) or SimpleNamespace(**kwargs),
    )
    cmd = _make_command(monkeypatch, color_name="DarkBlue2", random_digit=4)

    room = cmd.build_room()

    assert room.name == "Dark Blue2 Room"
    assert room.position == 4
    assert room.event is cmd.event
    assert len(created) == 1


def test_build_cfp_stage_creates_submissions_and_adds_extra_speakers(monkeypatch):
    cmd = _make_command(monkeypatch)
    fixed_now = datetime(2025, 5, 15, 12, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(cmd_mod, "now", lambda: fixed_now)

    talk_type = SimpleNamespace(name="Talk")
    workshop_type = SimpleNamespace(name="Workshop")
    cmd.event.submission_types = SimpleNamespace(
        get=lambda name__iexact: talk_type if name__iexact == "talk" else workshop_type
    )

    speaker_counter = 0

    def fake_build_speaker():
        nonlocal speaker_counter
        speaker_counter += 1
        return SimpleNamespace(id=speaker_counter)

    added_speakers = []
    created_submissions = []

    def fake_build_submission(speaker, submission_type, submission_time):
        sub = SimpleNamespace(
            speaker=speaker,
            submission_type=submission_type,
            submission_time=submission_time,
            speakers=SimpleNamespace(add=lambda spk: added_speakers.append((sub, spk))),
        )
        created_submissions.append(sub)
        return sub

    monkeypatch.setattr(cmd, "build_speaker", fake_build_speaker)
    monkeypatch.setattr(cmd, "build_submission", fake_build_submission)
    monkeypatch.setattr(cmd_mod.random, "shuffle", lambda seq: None)
    monkeypatch.setattr(cmd_mod.random, "choice", lambda seq: seq[0])

    cmd.build_cfp_stage()

    # min talk (40) + min workshop (13) = 53 submissions
    assert len(created_submissions) == 53
    # min extra speaker assignments = 5
    assert len(added_speakers) == 5
    # Verify submission times are within expected delta
    assert all(
        sub.submission_time >= fixed_now - timedelta(days=20)
        for sub in created_submissions
    )
