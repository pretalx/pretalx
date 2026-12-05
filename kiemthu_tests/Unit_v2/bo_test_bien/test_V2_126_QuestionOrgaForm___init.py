"""V2-126 (QuestionOrgaForm.__init__) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `event.submission_types.count()` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-126 (QuestionOrgaForm.__init__) — Bộ test Giá trị biên & Cận biên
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


def _make_event(sub_type_count):
    return SimpleNamespace(
        has_active_tracks=True,
        tracks=SimpleNamespace(all=lambda: ["tr"]),
        submission_types=SimpleNamespace(
            count=lambda: sub_type_count,
            all=lambda: [f"st-{i}" for i in range(sub_type_count)],
        ),
        teams=SimpleNamespace(all=lambda: ["tm"]),
    )


def test_V2_126_BB_05(stub_super_init):
    event = _make_event(0)
    inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "submission_types" not in form.fields


def test_V2_126_BB_06(stub_super_init):
    event = _make_event(1)
    inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "submission_types" in form.fields
    assert form.fields["submission_types"].queryset == ["st-0"]


def test_V2_126_BB_07(stub_super_init):
    event = _make_event(2)
    inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "submission_types" in form.fields
    assert form.fields["submission_types"].queryset == ["st-0", "st-1"]
