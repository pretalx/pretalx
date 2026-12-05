"""V2-126 (QuestionOrgaForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): event.submission_types.count()
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): instance.target (QuestionTarget), event.has_active_tracks, option_formset, `instance.target` (`QuestionTarget`)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.submission.interfaces.forms.question import QuestionOrgaForm
from pretalx.submission.models import QuestionTarget

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_event_bva(sub_type_count):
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
    event = _make_event_bva(0)
    inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "submission_types" not in form.fields

def test_V2_126_BB_06(stub_super_init):
    event = _make_event_bva(1)
    inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "submission_types" in form.fields
    assert form.fields["submission_types"].queryset == ["st-0"]

def test_V2_126_BB_07(stub_super_init):
    event = _make_event_bva(2)
    inst = SimpleNamespace(target=QuestionTarget.SUBMISSION, event=None)
    form = QuestionOrgaForm(event=event, instance=inst)
    assert "submission_types" in form.fields
    assert form.fields["submission_types"].queryset == ["st-0", "st-1"]
