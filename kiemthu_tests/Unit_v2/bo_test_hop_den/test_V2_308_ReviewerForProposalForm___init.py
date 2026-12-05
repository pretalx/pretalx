"""V2-308 (ReviewerForProposalForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.submissions
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.review_mapping["submission_to_assigned_reviewers"]
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django import forms
from pretalx.common.forms.widgets import EnhancedSelectMultiple
from pretalx.orga.forms.review import ReviewAssignmentForm, ReviewerForProposalForm

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _init_form_bva(monkeypatch, submissions):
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
    form = _init_form_bva(monkeypatch, [])
    assert len(form.fields) == 0

def test_V2_308_BB_05_near_boundary_one_submission(monkeypatch):
    s1 = SimpleNamespace(id=1, code="SUB1", title="T1", track=None)
    form = _init_form_bva(monkeypatch, [s1])
    assert list(form.fields.keys()) == ["SUB1"]

def test_V2_308_BB_06_near_boundary_two_submissions(monkeypatch):
    s1 = SimpleNamespace(id=1, code="SUB1", title="T1", track=None)
    s2 = SimpleNamespace(id=2, code="SUB2", title="T2", track=None)
    form = _init_form_bva(monkeypatch, [s1, s2])
    assert list(form.fields.keys()) == ["SUB1", "SUB2"]
