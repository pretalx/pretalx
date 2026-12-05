"""V2-005 (activitylog_object_parts) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): type(activitylog.content_object), submission.state, Answer.submission, Input [activitylog] → link_text
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.core.files import File

from django.core.files.base import ContentFile

from django.db.models import ManyToManyField

from django.utils.html import escape

from i18nfield.strings import LazyI18nString

from pretalx.common.language import get_locale_name

from pretalx.common.log import (
    activitylog_object_parts,
    resolve_log_changes,
    settings_form_fields,
    settings_keys,
    settings_snapshot,
)

from pretalx.common.models import ActivityLog

from pretalx.event.models import Event

from pretalx.person.models import SpeakerProfile

from tests.factories import (
    AnswerFactory,
    AnswerOptionFactory,
    EventFactory,
    MailTemplateFactory,
    QuestionFactory,
    QueuedMailFactory,
    ReviewFactory,
    RoomFactory,
    SubmissionCommentFactory,
    SubmissionFactory,
    TagFactory,
    TrackFactory,
    UserFactory,
)

def _make_form(json_fields=None, hierarkey_fields=None):
    attrs = {}
    if json_fields is not None:
        attrs["json_fields"] = json_fields
    if hierarkey_fields is not None:
        attrs["hierarkey_fields"] = hierarkey_fields
    return type("DynForm", (), {"Meta": type("Meta", (), attrs)})

@pytest.mark.django_db
def test_U045_BB_01():
    sub = SubmissionFactory(state="submitted", title="A <b>")
    assert activitylog_object_parts(ActivityLog(content_object=sub)) == ("Proposal", sub.orga_urls.base, "A &lt;b&gt;")

@pytest.mark.django_db
def test_U045_BB_02():
    sub = SubmissionFactory(state="accepted", title="A")
    assert activitylog_object_parts(ActivityLog(content_object=sub))[0] == "Session"

@pytest.mark.django_db
def test_U045_BB_03():
    sub = SubmissionFactory(state="confirmed", title="A <x>")
    comment = SubmissionCommentFactory(pk=7, submission=sub)
    text, url, link_text = activitylog_object_parts(ActivityLog(content_object=comment))
    assert text == "Session"
    assert url == sub.orga_urls.comments + "#comment-7"
    assert link_text == escape(sub.title)

@pytest.mark.django_db
def test_U045_BB_04():
    sub = SubmissionFactory(state="submitted")
    review = ReviewFactory(submission=sub)
    text, url, _ = activitylog_object_parts(ActivityLog(content_object=review))
    assert text == "Proposal"
    assert url == sub.orga_urls.reviews

@pytest.mark.django_db
def test_U045_BB_05():
    q = QuestionFactory(question="Bio")
    assert activitylog_object_parts(ActivityLog(content_object=q)) == ("Custom field", q.urls.base, "Bio")

@pytest.mark.django_db
def test_U045_BB_06():
    q = QuestionFactory(question="Size")
    opt = AnswerOptionFactory(question=q)
    assert activitylog_object_parts(ActivityLog(content_object=opt)) == ("Custom field", q.urls.base, "Size")

@pytest.mark.django_db
def test_U045_BB_07():
    sub = SubmissionFactory()
    q = QuestionFactory(event=sub.event, question="Size")
    ans = AnswerFactory(question=q, submission=sub)
    assert activitylog_object_parts(ActivityLog(content_object=ans)) == ("Response to custom field", sub.orga_urls.base, "Size")

@pytest.mark.django_db
def test_U045_BB_08():
    q = QuestionFactory(question="Size")
    ans = AnswerFactory(question=q, submission=None)
    assert activitylog_object_parts(ActivityLog(content_object=ans))[1] == q.urls.base

@pytest.mark.django_db
def test_U045_BB_09():
    event = EventFactory()
    assert activitylog_object_parts(ActivityLog(content_object=event.cfp)) == ("", event.cfp.urls.text, "Call for Proposals")

@pytest.mark.django_db
def test_U045_BB_10():
    tpl = MailTemplateFactory(subject="Welcome")
    assert activitylog_object_parts(ActivityLog(content_object=tpl)) == ("Email template", tpl.urls.base, "Welcome")

@pytest.mark.django_db
def test_U045_BB_11():
    mail = QueuedMailFactory(subject="")
    assert activitylog_object_parts(ActivityLog(content_object=mail)) == ("Email", mail.urls.base, mail.urls.base)

@pytest.mark.django_db
def test_U045_BB_12():
    profile = SpeakerProfile.objects.create(user=UserFactory(), event=EventFactory(), name="Jane")
    assert activitylog_object_parts(ActivityLog(content_object=profile)) == ("Speaker", profile.orga_urls.base, "Jane")

@pytest.mark.django_db
def test_U045_BB_13():
    event = EventFactory(name="DemoCon")
    assert activitylog_object_parts(ActivityLog(content_object=event)) == ("Event", event.orga_urls.base, "DemoCon")

@pytest.mark.django_db
def test_U045_BB_14():
    room = RoomFactory(name="Hall A")
    assert activitylog_object_parts(ActivityLog(content_object=room)) == ("", str(room.urls.base), "Hall A")

@pytest.mark.django_db
def test_U045_BB_15():
    assert activitylog_object_parts(ActivityLog(content_object=None)) == ("", "", "")
