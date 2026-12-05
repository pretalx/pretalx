"""V2-126 (QuestionOrgaForm.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `event.submission_types.count()`, `instance.target` (`QuestionTarget`), `event.has_active_tracks`, `option_formset` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-126 (QuestionOrgaForm.__init__) — Bộ test Phân hoạch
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


def _make_event(has_active_tracks=True, sub_type_count=2):
    return SimpleNamespace(
        has_active_tracks=has_active_tracks,
        tracks=SimpleNamespace(all=lambda: ["track-qs"]),
        submission_types=SimpleNamespace(
            count=lambda: sub_type_count,
            all=lambda: ["subtype-qs"],
        ),
        teams=SimpleNamespace(all=lambda: ["team-qs"]),
    )


def test_V2_126_BB_01(stub_super_init):
    event = _make_event(has_active_tracks=True, sub_type_count=2)
    inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None)
    fs = object()
    form = QuestionOrgaForm(event=event, option_formset=fs, instance=inst)
    assert form.event is event
    assert form.option_formset is fs
    assert inst.event is event
    assert form.target == QuestionTarget.SUBMISSION
    assert form.fields["icon"].required is False
    assert form.fields["identifier"].required is False
    assert "is_visible_to_reviewers" in form.fields
    assert form.fields["tracks"].queryset == ["track-qs"]
    assert form.fields["submission_types"].queryset == ["subtype-qs"]
    assert form.fields["limit_teams"].queryset == ["team-qs"]


def test_V2_126_BB_02(stub_super_init):
    event = _make_event(has_active_tracks=False, sub_type_count=0)
    inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert form.option_formset is None
    assert "is_visible_to_reviewers" in form.fields
    assert "tracks" not in form.fields
    assert "submission_types" not in form.fields
    assert form.fields["limit_teams"].queryset == ["team-qs"]


def test_V2_126_BB_03(stub_super_init):
    event = _make_event(has_active_tracks=True, sub_type_count=2)
    inst = SimpleNamespace(target=QuestionTarget.SPEAKER, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "is_visible_to_reviewers" in form.fields
    assert "tracks" not in form.fields
    assert "submission_types" not in form.fields


def test_V2_126_BB_04(stub_super_init):
    event = _make_event(has_active_tracks=True, sub_type_count=2)
    inst = SimpleNamespace(target=QuestionTarget.REVIEWER, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "is_visible_to_reviewers" not in form.fields
    assert "tracks" not in form.fields
    assert "submission_types" not in form.fields
    assert form.fields["limit_teams"].queryset == ["team-qs"]
