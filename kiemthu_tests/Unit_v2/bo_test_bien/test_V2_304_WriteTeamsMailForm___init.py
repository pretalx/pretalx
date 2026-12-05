"""V2-304 (WriteTeamsMailForm.__init__) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `reviewer_teams` (`event_reviewer_teams(self.event)`), `other_teams` (`self.event.teams.exclude(is_reviewer=True)`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-304 (WriteTeamsMailForm.__init__) — Bộ test Giá trị biên & Cận biên (BVA)
from types import SimpleNamespace

import pytest

from pretalx.mail.interfaces.forms import compose as compose_module
from pretalx.mail.interfaces.forms.compose import WriteMailBaseForm, WriteTeamsMailForm

pytestmark = pytest.mark.unit


def _init_form(monkeypatch, *, reviewer_teams, other_teams):
    all_list = list(reviewer_teams) + list(other_teams)
    event = SimpleNamespace(
        teams=SimpleNamespace(
            exclude=lambda **kwargs: list(other_teams),
            all=lambda: list(all_list),
        )
    )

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


def test_V2_304_BB_05_boundary_zero_reviewers_one_other(monkeypatch):
    o1 = SimpleNamespace(pk=10, name="O1")
    form = _init_form(monkeypatch, reviewer_teams=[], other_teams=[o1])

    assert form.fields["recipients"].choices == [(10, "O1")]


def test_V2_304_BB_06_boundary_one_reviewer_zero_others(monkeypatch):
    r1 = SimpleNamespace(pk=1, name="R1")
    form = _init_form(monkeypatch, reviewer_teams=[r1], other_teams=[])

    assert form.fields["recipients"].choices == [(1, "R1")]


def test_V2_304_BB_07_near_boundary_one_reviewer_one_other(monkeypatch):
    r1 = SimpleNamespace(pk=1, name="R1")
    o1 = SimpleNamespace(pk=10, name="O1")
    form = _init_form(monkeypatch, reviewer_teams=[r1], other_teams=[o1])

    choices = form.fields["recipients"].choices
    assert len(choices) == 2
    assert str(choices[0][0]) == "Reviewers"
    assert choices[0][1] == [(1, "R1")]
    assert str(choices[1][0]) == "Other teams"
    assert choices[1][1] == [(10, "O1")]
