"""V2-304 (WriteTeamsMailForm.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `reviewer_teams` (`event_reviewer_teams(self.event)`), `other_teams` (`self.event.teams.exclude(is_reviewer=True)`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-304 (WriteTeamsMailForm.__init__) — Bộ test Phân hoạch (Equivalence Partitioning)
from types import SimpleNamespace

import pytest

from pretalx.mail.interfaces.forms import compose as compose_module
from pretalx.mail.interfaces.forms.compose import WriteMailBaseForm, WriteTeamsMailForm

pytestmark = pytest.mark.unit


def _init_form(monkeypatch, *, reviewer_teams, other_teams, all_teams=None):
    all_list = list(all_teams) if all_teams is not None else list(reviewer_teams) + list(other_teams)
    teams_manager = SimpleNamespace(
        exclude=lambda **kwargs: list(other_teams),
        all=lambda: list(all_list),
    )
    event = SimpleNamespace(teams=teams_manager)

    def fake_super_init(self, *args, **kwargs):
        self.event = event
        self.fields = {
            "skip_queue": SimpleNamespace(),
            "recipients": SimpleNamespace(choices=[]),
        }

    monkeypatch.setattr(WriteMailBaseForm, "__init__", fake_super_init)
    monkeypatch.setattr(compose_module, "event_reviewer_teams", lambda ev: list(reviewer_teams))

    form = WriteTeamsMailForm.__new__(WriteTeamsMailForm)
    WriteTeamsMailForm.__init__(form)
    return form


def test_V2_304_BB_01_both_reviewer_and_other_teams(monkeypatch):
    r1 = SimpleNamespace(pk=1, name="R1")
    r2 = SimpleNamespace(pk=2, name="R2")
    o1 = SimpleNamespace(pk=3, name="O1")

    form = _init_form(monkeypatch, reviewer_teams=[r1, r2], other_teams=[o1])

    assert "skip_queue" not in form.fields
    choices = form.fields["recipients"].choices
    assert len(choices) == 2
    assert str(choices[0][0]) == "Reviewers"
    assert choices[0][1] == [(1, "R1"), (2, "R2")]
    assert str(choices[1][0]) == "Other teams"
    assert choices[1][1] == [(3, "O1")]


def test_V2_304_BB_02_only_other_teams(monkeypatch):
    o1 = SimpleNamespace(pk=3, name="O1")
    o2 = SimpleNamespace(pk=4, name="O2")

    form = _init_form(monkeypatch, reviewer_teams=[], other_teams=[o1, o2], all_teams=[o1, o2])

    assert "skip_queue" not in form.fields
    assert form.fields["recipients"].choices == [(3, "O1"), (4, "O2")]


def test_V2_304_BB_03_only_reviewer_teams(monkeypatch):
    r1 = SimpleNamespace(pk=1, name="R1")

    form = _init_form(monkeypatch, reviewer_teams=[r1], other_teams=[], all_teams=[r1])

    assert "skip_queue" not in form.fields
    assert form.fields["recipients"].choices == [(1, "R1")]


def test_V2_304_BB_04_no_teams(monkeypatch):
    form = _init_form(monkeypatch, reviewer_teams=[], other_teams=[], all_teams=[])

    assert "skip_queue" not in form.fields
    assert form.fields["recipients"].choices == []
