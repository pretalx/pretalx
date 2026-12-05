# V2-308 (ReviewerForProposalForm.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django import forms

from pretalx.orga.forms.review import ReviewAssignmentForm, ReviewerForProposalForm

pytestmark = pytest.mark.unit


def _init_form(monkeypatch, submissions, mapping):
    def fake_super_init(self, *args, **kwargs):
        self.submissions = list(submissions)
        self.review_mapping = {"submission_to_assigned_reviewers": dict(mapping)}
        self.fields = {}

    monkeypatch.setattr(ReviewAssignmentForm, "__init__", fake_super_init)
    monkeypatch.setattr(
        ReviewerForProposalForm,
        "get_review_choices_by_track",
        lambda self, track: [(1, f"Rev-{track}")],
    )

    form = ReviewerForProposalForm.__new__(ReviewerForProposalForm)
    ReviewerForProposalForm.__init__(form)
    return form


def test_V2_308_C2_loop_zero_iterations(monkeypatch):
    """Phủ nhánh L85->thoát hàm (0 lần lặp)."""
    form = _init_form(monkeypatch, [], {})
    assert form._review_choices_by_track == {}
    assert form.fields == {}


def test_V2_308_C2_loop_one_iteration(monkeypatch):
    """Phủ nhánh L85->L86 (lặp 1 lần rồi thoát)."""
    s1 = SimpleNamespace(id=1, code="S1", title="One", track="A")
    form = _init_form(monkeypatch, [s1], {1: [99]})

    assert list(form.fields.keys()) == ["S1"]
    assert isinstance(form.fields["S1"], forms.MultipleChoiceField)
    assert form.fields["S1"].initial == [99]


def test_V2_308_C2_loop_two_iterations(monkeypatch):
    """Phủ nhánh L85->L86 (lặp 2 lần: 1 có mapping, 1 không có mapping)."""
    s1 = SimpleNamespace(id=1, code="S1", title="One", track="A")
    s2 = SimpleNamespace(id=2, code="S2", title="Two", track="B")
    form = _init_form(monkeypatch, [s1, s2], {1: [10]})

    assert list(form.fields.keys()) == ["S1", "S2"]
    assert form.fields["S1"].initial == [10]
    assert form.fields["S2"].initial == []
