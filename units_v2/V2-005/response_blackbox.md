# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-005` (`activitylog_object_parts`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/log.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_005_activitylog_object_parts.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Type(activitylog.content_object) | P1: Submission; P2: SubmissionComment; P3: Review; P4: Question; P5: AnswerOption; P6: Answer; P7: CfP; P8: MailTemplate; P9: QueuedMail; P10: SpeakerProfile; P11: Event; P12: model khác có urls/orga_urls và __str__ riêng | P13: None hoặc model không có __str__ riêng/không có urls → ('','','') |
| Submission.state | P1: accepted/confirmed → 'Session'; P2: trạng thái khác → 'Proposal' | — |
| Answer.submission | P1: có → url submission; P2: None → url question | — |
| Link_text | P1: khác rỗng → escape; P2: rỗng → dùng url | — |

## 3. Bảng Test Case Hộp đen hợp nhất (15 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-005-BB-01` | Phân hoạch | type(activitylog.content_object): P1; submission.state: P2; link_text: P1 | Submission state='submitted' title='A <b>' | activitylog_object_parts(log) | Trả về ('Proposal', submission.orga_urls.base, 'A &lt;b&gt;') | Đúng như kết quả mong đợi | **Pass** |
| `V2-005-BB-02` | Phân hoạch | type(activitylog.content_object): P1; submission.state: P1; link_text: P1 | Submission state='accepted' title='A' | activitylog_object_parts(log) | text=='Session' | Đúng như kết quả mong đợi | **Pass** |
| `V2-005-BB-03` | Phân hoạch | type(activitylog.content_object): P2; submission.state: P1; link_text: P1 | SubmissionComment pk=7 của submission confirmed | activitylog_object_parts(log) | url==submission.orga_urls.comments+'#comment-7'; text 'Session'; link_text=escape(title) | Đúng như kết quả mong đợi | **Pass** |
| `V2-005-BB-04` | Phân hoạch | type(activitylog.content_object): P3; submission.state: P2; link_text: P1 | Review của submission submitted | activitylog_object_parts(log) | url==submission.orga_urls.reviews; text 'Proposal' | Đúng như kết quả mong đợi | **Pass** |
| `V2-005-BB-05` | Phân hoạch | type(activitylog.content_object): P4; link_text: P1 | Question question='Bio' | activitylog_object_parts(log) | ('Custom field', question.urls.base, 'Bio') | Đúng như kết quả mong đợi | **Pass** |
| `V2-005-BB-06` | Phân hoạch | type(activitylog.content_object): P5; link_text: P1 | AnswerOption của question 'Size' | activitylog_object_parts(log) | ('Custom field', option.question.urls.base, 'Size') | Đúng như kết quả mong đợi | **Pass** |
| `V2-005-BB-07` | Phân hoạch | type(activitylog.content_object): P6; Answer.submission: P1; link_text: P1 | Answer có submission, question 'Size' | activitylog_object_parts(log) | ('Response to custom field', submission.orga_urls.base, 'Size') | Đúng như kết quả mong đợi | **Pass** |
| `V2-005-BB-08` | Phân hoạch | type(activitylog.content_object): P6; Answer.submission: P2 | Answer submission=None (câu hỏi speaker) | activitylog_object_parts(log) | url==question.urls.base | Đúng như kết quả mong đợi | **Pass** |
| `V2-005-BB-09` | Phân hoạch | type(activitylog.content_object): P7 | CfP của event | activitylog_object_parts(log) | ('', cfp.urls.text, 'Call for Proposals') | Đúng như kết quả mong đợi | **Pass** |
| `V2-005-BB-10` | Phân hoạch | type(activitylog.content_object): P8; link_text: P1 | MailTemplate subject='Welcome' | activitylog_object_parts(log) | ('Email template', template.urls.base, 'Welcome') | Đúng như kết quả mong đợi | **Pass** |
| `V2-005-BB-11` | Phân hoạch | type(activitylog.content_object): P9; link_text: P2 | QueuedMail subject='' | activitylog_object_parts(log) | ('Email', mail.urls.base, mail.urls.base) — link_text rơi về url | Đúng như kết quả mong đợi | **Pass** |
| `V2-005-BB-12` | Phân hoạch | type(activitylog.content_object): P10; link_text: P1 | SpeakerProfile tên hiển thị 'Jane' | activitylog_object_parts(log) | ('Speaker', profile.orga_urls.base, 'Jane') | Đúng như kết quả mong đợi | **Pass** |
| `V2-005-BB-13` | Phân hoạch | type(activitylog.content_object): P11; link_text: P1 | Event name='DemoCon' | activitylog_object_parts(log) | ('Event', event.orga_urls.base, 'DemoCon') | Đúng như kết quả mong đợi | **Pass** |
| `V2-005-BB-14` | Phân hoạch | type(activitylog.content_object): P12; link_text: P1 | content_object=Room 'Hall A' (có urls.base, __str__) | activitylog_object_parts(log) | ('', str(room.urls.base), 'Hall A') | Đúng như kết quả mong đợi | **Pass** |
| `V2-005-BB-15` | Phân hoạch | type(activitylog.content_object): P13 | content_object=None (đối tượng đã xoá) | activitylog_object_parts(log) | Trả về ('', '', '') | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_005_activitylog_object_parts.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_005_activitylog_object_parts.py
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
```
