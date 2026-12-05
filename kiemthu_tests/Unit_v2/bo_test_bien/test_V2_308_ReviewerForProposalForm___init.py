"""V2-308 (ReviewerForProposalForm.__init__) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.submissions` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-308 (ReviewerForProposalForm.__init__) — Bộ test Giá trị biên & Cận biên (BVA)
from types import SimpleNamespace

import pytest

from pretalx.orga.forms.review import ReviewAssignmentForm, ReviewerForProposalForm

pytestmark = pytest.mark.unit


def _init_form(monkeypatch, submissions):
    def fake_super_init(self, *args, **kwargs):
        self.submissions = list(submissions)
        self.review_mapping = {"submission_to_assigned_reviewers": {}}
        self.fields = {}

    monkeypatch.setattr(ReviewAssignmentForm, "__init__", fake_super_init)
    monkeypatch.setattr(
        ReviewerForProposalForm,
        "get_review_choices_by_track",
        lambda self, track: [(1, "Rev")],
    )

    form = ReviewerForProposalForm.__new__(ReviewerForProposalForm)
    ReviewerForProposalForm.__init__(form)
    return form


def test_V2_308_BB_04_boundary_zero_submissions(monkeypatch):
    form = _init_form(monkeypatch, [])
    assert len(form.fields) == 0


def test_V2_308_BB_05_near_boundary_one_submission(monkeypatch):
    s1 = SimpleNamespace(id=1, code="SUB1", title="T1", track=None)
    form = _init_form(monkeypatch, [s1])
    assert list(form.fields.keys()) == ["SUB1"]


def test_V2_308_BB_06_near_boundary_two_submissions(monkeypatch):
    s1 = SimpleNamespace(id=1, code="SUB1", title="T1", track=None)
    s2 = SimpleNamespace(id=2, code="SUB2", title="T2", track=None)
    form = _init_form(monkeypatch, [s1, s2])
    assert list(form.fields.keys()) == ["SUB1", "SUB2"]
