# V2-304 (WriteTeamsMailForm.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.mail.interfaces.forms import compose as compose_module
from pretalx.mail.interfaces.forms.compose import WriteMailBaseForm, WriteTeamsMailForm

pytestmark = pytest.mark.unit


def _run_init(monkeypatch, *, reviewer_teams, other_teams, all_teams):
    exclude_calls = []

    def fake_exclude(**kwargs):
        exclude_calls.append(kwargs)
        return list(other_teams)

    event = SimpleNamespace(
        teams=SimpleNamespace(exclude=fake_exclude, all=lambda: list(all_teams))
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
    return form, exclude_calls


def test_V2_304_C2_branch_L53_true_grouped_choices(monkeypatch):
    """Phủ nhánh L53->L54 (Đúng): cả reviewer_teams và other_teams đều không rỗng."""
    r1 = SimpleNamespace(pk=1, name="Rev")
    o1 = SimpleNamespace(pk=2, name="Org")

    form, exclude_calls = _run_init(
        monkeypatch, reviewer_teams=[r1], other_teams=[o1], all_teams=[r1, o1]
    )

    assert "skip_queue" not in form.fields
    assert exclude_calls == [{"is_reviewer": True}]
    choices = form.fields["recipients"].choices
    assert len(choices) == 2
    assert choices[0][1] == [(1, "Rev")]
    assert choices[1][1] == [(2, "Org")]


def test_V2_304_C2_branch_L53_false_flat_choices(monkeypatch):
    """Phủ nhánh L53->L59 (Sai): reviewer_teams hoặc other_teams rỗng."""
    o1 = SimpleNamespace(pk=2, name="Org")

    form, exclude_calls = _run_init(
        monkeypatch, reviewer_teams=[], other_teams=[o1], all_teams=[o1]
    )

    assert "skip_queue" not in form.fields
    assert exclude_calls == [{"is_reviewer": True}]
    assert form.fields["recipients"].choices == [(2, "Org")]
