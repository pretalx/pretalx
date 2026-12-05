# V2-126 (QuestionOrgaForm.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest

from pretalx.submission.interfaces.forms.question import QuestionOrgaForm
from pretalx.submission.models import QuestionTarget

pytestmark = pytest.mark.unit


@pytest.fixture
def stub_super_init(monkeypatch):
    def fake_init(self, *args, **kwargs):
        self.instance = kwargs["instance"]
        self.fields = {
            "icon": SimpleNamespace(required=True),
            "identifier": SimpleNamespace(required=True),
            "is_visible_to_reviewers": SimpleNamespace(),
            "tracks": SimpleNamespace(queryset=None),
            "submission_types": SimpleNamespace(queryset=None),
            "limit_teams": SimpleNamespace(queryset=None),
        }

    monkeypatch.setattr(QuestionOrgaForm.__mro__[1], "__init__", fake_init)


def _make_event(has_active_tracks, sub_type_count):
    return SimpleNamespace(
        has_active_tracks=has_active_tracks,
        tracks=SimpleNamespace(all=lambda: "tracks_qs"),
        submission_types=SimpleNamespace(
            count=lambda: sub_type_count,
            all=lambda: "subtypes_qs",
        ),
        teams=SimpleNamespace(all=lambda: "teams_qs"),
    )


def test_c2_submission_with_tracks_and_subtypes(stub_super_init):
    """Phủ nhánh L448→L450 (Sai), L450→L453 (Sai), L454→L460 (Sai)."""
    event = _make_event(has_active_tracks=True, sub_type_count=1)
    inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "is_visible_to_reviewers" in form.fields
    assert form.fields["tracks"].queryset == "tracks_qs"
    assert form.fields["submission_types"].queryset == "subtypes_qs"
    assert form.fields["limit_teams"].queryset == "teams_qs"


def test_c2_reviewer_pops_all_three(stub_super_init):
    """Phủ nhánh L448→L449 (Đúng), L450→L451 (Đúng), L454→L458 (Đúng)."""
    event = _make_event(has_active_tracks=True, sub_type_count=1)
    inst = SimpleNamespace(target=QuestionTarget.REVIEWER, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "is_visible_to_reviewers" not in form.fields
    assert "tracks" not in form.fields
    assert "submission_types" not in form.fields
    assert form.fields["limit_teams"].queryset == "teams_qs"


def test_c2_submission_without_tracks_and_without_subtypes(stub_super_init):
    """Phủ nhánh phụ `not event.has_active_tracks` (L450→L451) và `not event.submission_types.count()` (L454→L458)."""
    event = _make_event(has_active_tracks=False, sub_type_count=0)
    inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "is_visible_to_reviewers" in form.fields
    assert "tracks" not in form.fields
    assert "submission_types" not in form.fields
