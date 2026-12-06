"""V2-005 (activitylog_object_parts) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): type(activitylog.content_object), submission.state, Answer.submission, Input [activitylog] → link_text
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from django.utils.html import escape
from pretalx.common.log import activitylog_object_parts
from pretalx.event.models import Event
from pretalx.mail.models import MailTemplate, QueuedMail
from pretalx.person.models import SpeakerProfile
from pretalx.submission.models import (
    Answer,
    AnswerOption,
    CfP,
    Question,
    Review,
    Submission,
    SubmissionComment,
)


def _sub(*, state="submitted", title="Title", code="S1"):
    sub = MagicMock(spec=Submission)
    sub.state = state
    sub.title = title
    sub.orga_urls = SimpleNamespace(
        base=f"/orga/submissions/{code}",
        comments=f"/orga/submissions/{code}/comments",
        reviews=f"/orga/submissions/{code}/reviews",
    )
    return sub


def _question(text="Bio"):
    q = MagicMock(spec=Question)
    q.question = text
    q.urls = SimpleNamespace(base="/orga/cfp/questions/1")
    return q


def _log(obj):
    return SimpleNamespace(content_object=obj)


def test_V2_005_BB_01():
    sub = _sub(state="submitted", title="A <b>")
    assert activitylog_object_parts(_log(sub)) == ("Proposal", sub.orga_urls.base, "A &lt;b&gt;")


def test_V2_005_BB_02():
    sub = _sub(state="accepted", title="A")
    assert activitylog_object_parts(_log(sub))[0] == "Session"


def test_V2_005_BB_03():
    sub = _sub(state="confirmed", title="A <x>")
    comment = MagicMock(spec=SubmissionComment)
    comment.pk = 7
    comment.submission = sub
    text, url, link_text = activitylog_object_parts(_log(comment))
    assert text == "Session"
    assert url == sub.orga_urls.comments + "#comment-7"
    assert link_text == escape(sub.title)


def test_V2_005_BB_04():
    sub = _sub(state="submitted")
    review = MagicMock(spec=Review)
    review.submission = sub
    text, url, _ = activitylog_object_parts(_log(review))
    assert text == "Proposal"
    assert url == sub.orga_urls.reviews


def test_V2_005_BB_05():
    q = _question("Bio")
    assert activitylog_object_parts(_log(q)) == ("Custom field", q.urls.base, "Bio")


def test_V2_005_BB_06():
    q = _question("Size")
    opt = MagicMock(spec=AnswerOption)
    opt.question = q
    assert activitylog_object_parts(_log(opt)) == ("Custom field", q.urls.base, "Size")


def test_V2_005_BB_07():
    sub = _sub()
    q = _question("Size")
    ans = MagicMock(spec=Answer)
    ans.submission = sub
    ans.question = q
    assert activitylog_object_parts(_log(ans)) == (
        "Response to custom field",
        sub.orga_urls.base,
        "Size",
    )


def test_V2_005_BB_08():
    q = _question("Size")
    ans = MagicMock(spec=Answer)
    ans.submission = None
    ans.question = q
    assert activitylog_object_parts(_log(ans))[1] == q.urls.base


def test_V2_005_BB_09():
    cfp = MagicMock(spec=CfP)
    cfp.urls = SimpleNamespace(text="/orga/cfp/flow")
    assert activitylog_object_parts(_log(cfp)) == ("", cfp.urls.text, "Call for Proposals")


def test_V2_005_BB_10():
    tpl = MagicMock(spec=MailTemplate)
    tpl.subject = "Welcome"
    tpl.urls = SimpleNamespace(base="/orga/mails/templates/1")
    assert activitylog_object_parts(_log(tpl)) == ("Email template", tpl.urls.base, "Welcome")


def test_V2_005_BB_11():
    mail = MagicMock(spec=QueuedMail)
    mail.subject = ""
    mail.urls = SimpleNamespace(base="/orga/mails/1")
    assert activitylog_object_parts(_log(mail)) == ("Email", mail.urls.base, mail.urls.base)


def test_V2_005_BB_12():
    profile = MagicMock(spec=SpeakerProfile)
    profile.orga_urls = SimpleNamespace(base="/orga/speakers/1")
    profile.get_display_name = lambda: "Jane"
    assert activitylog_object_parts(_log(profile)) == ("Speaker", profile.orga_urls.base, "Jane")


def test_V2_005_BB_13():
    event = MagicMock(spec=Event)
    event.name = "DemoCon"
    event.orga_urls = SimpleNamespace(base="/orga/event")
    assert activitylog_object_parts(_log(event)) == ("Event", event.orga_urls.base, "DemoCon")


def test_V2_005_BB_14():
    class _FakeRoom:
        urls = SimpleNamespace(base="/orga/schedule/rooms/1")

        def __str__(self):
            return "Hall A"

    room = _FakeRoom()
    assert activitylog_object_parts(_log(room)) == ("", str(room.urls.base), "Hall A")


def test_V2_005_BB_15():
    assert activitylog_object_parts(_log(None)) == ("", "", "")
