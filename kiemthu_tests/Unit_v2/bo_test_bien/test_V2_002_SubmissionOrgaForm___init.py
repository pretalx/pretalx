"""V2-002 (SubmissionOrgaForm.__init__) — Bộ test Biên & Cận biên mạnh (Robust BVA).

Biến đầu vào được xét biên (chỉ xét biến truyền vào, KHÔNG xét biến cục bộ):
  1. event.content_locales (số lượng phần tử, int, bước ε = 1, mốc biên B = 1, Norm = ["en", "de", "fr"] (3 phần tử)):
     - Cận biên dưới (B - 1 = 0): []        -> V2-002-BB-12
     - Đúng biên     (B     = 1): ["en"]    -> U003-BB-08
     - Cận biên trên (B + 1 = 2): ["en", "de"] -> U003-BB-10
  2. event.submission_types (số lượng loại bài, int, bước ε = 1, mốc biên B = 1, Norm = 3 loại bài):
     - Cận biên dưới (B - 1 = 0): 0 loại bài (stub queryset rỗng) -> V2-002-BB-13
     - Đúng biên     (B     = 1): 1 loại bài -> U003-BB-09
     - Cận biên trên (B + 1 = 2): 2 loại bài -> U003-BB-11

Biến đầu vào KHÔNG xét biên (giữ cố định ở giá trị Norm theo nguyên tắc OFAT):
  - instance = None (bài mới)
  - anonymise = False
  - event.tags = rỗng, event.has_active_tracks = False, present_multiple_times = False
  - duration.required = False (điều kiện nền khi xét submission_types)

Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc
One-Factor-at-a-Time (OFAT: mỗi test case chỉ đặt 1 biến tại đúng điểm biên/cận biên, mọi biến
đầu vào còn lại giữ nguyên giá trị Norm).
"""

import pytest

from pretalx.common.text.phrases import phrases
from pretalx.submission.interfaces.forms.submission import SubmissionOrgaForm
from pretalx.submission.models import Submission, SubmissionType
from tests.factories import EventFactory, SubmissionTypeFactory


DURATION_HELP = " " + str(phrases.base.duration_help)
BASE_DURATION_HELP = str(Submission._meta.get_field("duration").help_text)


@pytest.fixture
def norm_ev(db):
    """Dựng event ở trạng thái Norm chung cho tất cả các biến nền (OFAT)."""
    ev = EventFactory(content_locales=["en", "de", "fr"])
    # Norm cho submission_types = 3 loại bài (1 mặc định + 2 tạo thêm)
    SubmissionTypeFactory(event=ev)
    SubmissionTypeFactory(event=ev)
    return ev


def test_V2_002_BB_12_content_locales_near_lower_0(norm_ev):
    """Cận biên dưới (B - 1 = 0): len(event.content_locales) == 0, các biến khác = Norm."""
    norm_ev.content_locales = []
    norm_ev.save()
    form = SubmissionOrgaForm(norm_ev)
    assert "content_locale" in form.fields
    assert list(form.fields["content_locale"].choices) == []


def test_U003_BB_08(norm_ev):
    """Biên (B = 1): len(event.content_locales) == 1, các biến khác = Norm."""
    norm_ev.content_locales = ["en"]
    norm_ev.save()
    assert "content_locale" not in SubmissionOrgaForm(norm_ev).fields


def test_U003_BB_10(norm_ev):
    """Cận biên trên (B + 1 = 2): len(event.content_locales) == 2, các biến khác = Norm."""
    norm_ev.content_locales = ["en", "de"]
    norm_ev.save()
    form = SubmissionOrgaForm(norm_ev)
    assert form.fields["content_locale"].choices == norm_ev.named_content_locales


def test_V2_002_BB_13_submission_types_near_lower_0(db, monkeypatch):
    """Cận biên dưới (B - 1 = 0): event.submission_types có 0 phần tử, các biến khác = Norm."""
    ev = EventFactory(content_locales=["en", "de", "fr"])
    monkeypatch.setattr(ev.submission_types, "all", lambda: SubmissionType.objects.none())
    form = SubmissionOrgaForm(ev)
    assert form.fields["duration"].help_text == BASE_DURATION_HELP


def test_U003_BB_09(db):
    """Biên (B = 1): event.submission_types có 1 phần tử, các biến khác = Norm."""
    ev = EventFactory(content_locales=["en", "de", "fr"])
    form = SubmissionOrgaForm(ev)
    assert form.fields["duration"].help_text == BASE_DURATION_HELP


def test_U003_BB_11(db):
    """Cận biên trên (B + 1 = 2): event.submission_types có 2 phần tử, các biến khác = Norm."""
    ev = EventFactory(content_locales=["en", "de", "fr"])
    SubmissionTypeFactory(event=ev)
    form = SubmissionOrgaForm(ev)
    assert form.fields["duration"].help_text == BASE_DURATION_HELP + DURATION_HELP
