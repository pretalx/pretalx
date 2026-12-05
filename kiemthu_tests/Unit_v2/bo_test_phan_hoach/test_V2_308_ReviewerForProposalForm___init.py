"""V2-308 (ReviewerForProposalForm.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.submissions`, `self.review_mapping["submission_to_assigned_reviewers"]` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-308 (ReviewerForProposalForm.__init__) — Bộ test Phân hoạch (Equivalence Partitioning)
from types import SimpleNamespace

import pytest
from django import forms

from pretalx.common.forms.widgets import EnhancedSelectMultiple
from pretalx.orga.forms.review import ReviewAssignmentForm, ReviewerForProposalForm

pytestmark = pytest.mark.unit


def _init_form(monkeypatch, *, submissions, mapping, choices_by_track=None):
    choices_map = choices_by_track or {}

    def fake_super_init(self, *args, **kwargs):
        self.submissions = list(submissions)
        self.review_mapping = {"submission_to_assigned_reviewers": dict(mapping)}
        self.fields = {}

    monkeypatch.setattr(ReviewAssignmentForm, "__init__", fake_super_init)
    monkeypatch.setattr(
        ReviewerForProposalForm,
        "get_review_choices_by_track",
        lambda self, track: list(choices_map.get(track, [(1, "Rev 1")])),
    )

    form = ReviewerForProposalForm.__new__(ReviewerForProposalForm)
    ReviewerForProposalForm.__init__(form)
    return form


def test_V2_308_BB_01_empty_submissions(monkeypatch):
    form = _init_form(monkeypatch, submissions=[], mapping={})

    assert form._review_choices_by_track == {}
    assert form.fields == {}


def test_V2_308_BB_02_submission_with_initial_assignments(monkeypatch):
    s1 = SimpleNamespace(id=10, code="SUB1", title="Talk 1", track="T1")
    form = _init_form(
        monkeypatch,
        submissions=[s1],
        mapping={10: [101, 102]},
        choices_by_track={"T1": [(101, "Alice"), (102, "Bob")]},
    )

    field = form.fields["SUB1"]
    assert isinstance(field, forms.MultipleChoiceField)
    assert isinstance(field.widget, EnhancedSelectMultiple)
    assert field.initial == [101, 102]
    assert field.label == "Talk 1"
    assert field.required is False
    assert list(field.choices) == [(101, "Alice"), (102, "Bob")]


def test_V2_308_BB_03_submission_without_mapping_defaults_empty(monkeypatch):
    s2 = SimpleNamespace(id=20, code="SUB2", title="Talk 2", track="T2")
    form = _init_form(monkeypatch, submissions=[s2], mapping={})

    field = form.fields["SUB2"]
    assert field.initial == []
    assert field.label == "Talk 2"
    assert field.required is False
