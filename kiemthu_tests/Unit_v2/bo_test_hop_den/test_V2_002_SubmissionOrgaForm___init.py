"""V2-002 (SubmissionOrgaForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số event.content_locales, số submission_types & duration.required, event.submission_types
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [self, event, anonymise] → instance, Input [self, event, anonymise] → slot wip của instance (start not null), anonymise, Input [self, event, anonymise] → instance.anonymised (khi anonymise), event.tags tồn tại, feature flag present_multiple_times, event.has_active_tracks, instance
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace
import pytest
from django import forms
from django.forms.utils import ErrorDict
from django.utils import timezone
from pretalx.common.text.phrases import phrases
from pretalx.submission.interfaces.forms.submission import (
    InfoForm,
    SubmissionInfoForm,
    SubmissionOrgaForm,
)
from pretalx.submission.models import Submission
from tests.factories import (
    EventFactory,
    RoomFactory,
    SpeakerRoleFactory,
    SubmissionFactory,
    SubmissionInvitationFactory,
    SubmissionTypeFactory,
    SubmitterAccessCodeFactory,
    TagFactory,
    TalkSlotFactory,
    TrackFactory,
)
from tests.factories import EventFactory
from pretalx.submission.interfaces.forms.submission import SubmissionOrgaForm
from pretalx.submission.models import Submission, SubmissionType
from tests.factories import EventFactory, SubmissionTypeFactory

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

@pytest.fixture
def event(db):
    return EventFactory()

DURATION_HELP = " " + str(phrases.base.duration_help)

BASE_DURATION_HELP = str(Submission._meta.get_field("duration").help_text)

@pytest.fixture
def ev(db):
    return EventFactory()

def set_cfp_field(event, key, **conf):
    event.cfp.fields[key] = conf
    event.cfp.save()

def at(event, hour, minute=0, second=0):
    return dt.datetime.combine(
        event.date_from, dt.time(hour, minute, second), tzinfo=event.tz
    )

def prefill(event, initial, instance=None, access_code=None):
    fake = SimpleNamespace(event=event, access_code=access_code)
    SubmissionInfoForm._prefill_initial(fake, initial, instance=instance)
    return initial

def clean_speakers(event, emails, max_speakers=None, instance=None):
    set_cfp_field(event, "additional_speaker", visibility="optional", max=max_speakers)
    form = InfoForm(event, instance=instance)
    form.cleaned_data = {"additional_speaker": emails}
    return form.clean_additional_speaker()

def draft(event, invitations=()):
    sub = SubmissionFactory(event=event, state="draft")
    SpeakerRoleFactory(submission=sub)
    for email in invitations:
        SubmissionInvitationFactory(submission=sub, email=email)
    return sub

@pytest.fixture
def signup_ev(ev):
    ev.feature_flags["attendee_signup"] = True
    ev.save()
    return ev

def run_orga_clean(event, start=None, end=None, room=None):
    form = SubmissionOrgaForm(event)
    form.cleaned_data = {"start": start, "end": end, "room": room}
    form._errors = ErrorDict()
    form.clean()
    return form._errors

def test_U003_BB_01(ev):
    SubmissionTypeFactory(event=ev)
    form = SubmissionOrgaForm(ev)
    state = form.fields["state"]
    assert "draft" not in [c[0] for c in state.choices]
    assert state.initial == "submitted"
    assert {"room", "start", "end"} <= set(form.fields)
    assert not {"tags", "track", "content_locale", "slot_count"} & set(form.fields)
    assert form.fields["duration"].help_text.endswith(DURATION_HELP)

def test_U003_BB_02(ev):
    tag = TagFactory(event=ev)
    track = TrackFactory(event=ev)
    ev.content_locales = ["en", "de"]
    ev.feature_flags["present_multiple_times"] = True
    ev.save()
    inst = SubmissionFactory(event=ev, state="accepted", track=track)
    room = RoomFactory(event=ev)
    slot = TalkSlotFactory(
        submission=inst, room=room, start=at(ev, 10), end=at(ev, 10, 30)
    )
    form = SubmissionOrgaForm(ev, instance=inst)
    assert "state" not in form.fields
    assert form.fields["room"].initial == room
    assert form.fields["start"].initial == slot.local_start
    assert form.fields["end"].initial == slot.local_end
    assert list(form.fields["tags"].queryset) == [tag]
    assert form.fields["tags"].required is False
    assert "slot_count" in form.fields
    assert list(form.fields["track"].queryset) == [track]
    assert form.fields["content_locale"].choices == ev.named_content_locales
    assert form.fields["duration"].help_text == BASE_DURATION_HELP

def test_U003_BB_03(ev):
    inst = SubmissionFactory(event=ev, state="confirmed")
    form = SubmissionOrgaForm(ev, instance=inst)
    for name in ("room", "start", "end"):
        assert form.fields[name].initial is None

def test_U003_BB_04(ev):
    inst = SubmissionFactory(event=ev, state="submitted")
    form = SubmissionOrgaForm(ev, instance=inst)
    assert not {"state", "room", "start", "end"} & set(form.fields)

def test_U003_BB_05(ev):
    inst = SubmissionFactory(event=ev, title="Real", abstract="Abs")
    inst.anonymised = {"title": "Anon"}
    form = SubmissionOrgaForm(ev, instance=inst, anonymise=True)
    assert form.initial["title"] == "Anon"
    assert form.initial["abstract"] == "Abs"
    assert form.instance is not inst and form.instance.pk is None
    assert "state" not in form.fields

def test_U003_BB_06(ev):
    inst = SubmissionFactory(event=ev, title="Real")
    inst.anonymised = None
    form = SubmissionOrgaForm(ev, instance=inst, anonymise=True)
    assert form.initial["title"] == "Real"

@pytest.mark.xfail(
    reason="NGHI LỖI: anonymise=True không kiểm tra instance None (AttributeError)",
    raises=AttributeError,
    strict=True,
)
def test_U003_BB_07(ev):
    SubmissionOrgaForm(ev, anonymise=True)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
