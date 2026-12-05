"""V2-304 (WriteTeamsMailForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): reviewer_teams (event_reviewer_teams(self.event)), other_teams (self.event.teams.exclude(is_reviewer=True)), `reviewer_teams` (`event_reviewer_teams(self.event)`), `other_teams` (`self.event.teams.exclude(is_reviewer=True)`)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.mail.interfaces.forms import compose as compose_module
from pretalx.mail.interfaces.forms.compose import WriteMailBaseForm, WriteTeamsMailForm

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _init_form_bva(monkeypatch, *, reviewer_teams, other_teams):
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
    form = _init_form_bva(monkeypatch, reviewer_teams=[], other_teams=[o1])

    assert form.fields["recipients"].choices == [(10, "O1")]

def test_V2_304_BB_06_boundary_one_reviewer_zero_others(monkeypatch):
    r1 = SimpleNamespace(pk=1, name="R1")
    form = _init_form_bva(monkeypatch, reviewer_teams=[r1], other_teams=[])

    assert form.fields["recipients"].choices == [(1, "R1")]

def test_V2_304_BB_07_near_boundary_one_reviewer_one_other(monkeypatch):
    r1 = SimpleNamespace(pk=1, name="R1")
    o1 = SimpleNamespace(pk=10, name="O1")
    form = _init_form_bva(monkeypatch, reviewer_teams=[r1], other_teams=[o1])

    choices = form.fields["recipients"].choices
    assert len(choices) == 2
    assert str(choices[0][0]) == "Reviewers"
    assert choices[0][1] == [(1, "R1")]
    assert str(choices[1][0]) == "Other teams"
    assert choices[1][1] == [(10, "O1")]
