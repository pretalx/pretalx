# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-005` (`activitylog_object_parts`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/log.py` (dòng 504–560)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_005_activitylog_object_parts.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 30`, `E = 42`, `V(G) = 14`, `C2 = 26/26 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-005-WB-01 | `START → 1 → 2 → 28 → EXIT ; START → 1 → 3 → 4 → 28 → EXIT ; START → 1 → 3 → 5 → 6 → 28 → EXIT ; START → 1 → 3 → 5 → 7 → 8 → 28 → EXIT ; START → 1 → 3 → 5 → 7 → 9 → 10 → 28 → EXIT ; START → 1 → 3 → 5 → 7 → 9 → 11 → 12 → 13 → 15 → 28 → EXIT ; START → 1 → 3 → 5 → 7 → 9 → 11 → 16 → 17 → 28 → EXIT ; START → 1 → 3 → 5 → 7 → 9 → 11 → 12 → 14 → 15 → 28 → EXIT ; START → 1 → 3 → 5 → 7 → 9 → 11 → 16 → 18 → 19 → 28 → EXIT ; START → 1 → 3 → 5 → 7 → 9 → 11 → 16 → 18 → 20 → 21 → 28 → EXIT ; START → 1 → 3 → 5 → 7 → 9 → 11 → 16 → 18 → 20 → 22 → 23 → 28 → EXIT ; START → 1 → 3 → 5 → 7 → 9 → 11 → 16 → 18 → 20 → 22 → 24 → 25 → 28 → EXIT ; START → 1 → 3 → 5 → 7 → 9 → 11 → 16 → 18 → 20 → 22 → 24 → 26 → 27 → 28 → EXIT ; START → 1 → 3 → 5 → 7 → 9 → 11 → 16 → 18 → 20 → 22 → 24 → 26 → 28 → EXIT` | L508→L509 (Đúng); L508→L512 (Sai); L512→L513 (Đúng); L512→L519 (Sai); L519→L520 (Đúng); L519→L523 (Sai); L523→L524 (Đúng); L523→L527 (Sai); L527→L528 (Đúng); L527→L531 (Sai); L531→L532 (Đúng); L531→L538 (Sai); L532→L533 (Đúng); L532→L535 (Sai); L538→L539 (Đúng); L538→L541 (Sai); L541→L542 (Đúng); L541→L545 (Sai); L545→L546 (Đúng); L545→L549 (Sai); L549→L550 (Đúng); L549→L553 (Sai); L553→L554 (Đúng); L553→L557 (Sai); L557→L558 (Đúng); L557→L559 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-005-WB-01 | P1 | `test_activitylog_object_parts_covers_all_model_and_fallback_branches` | sub_obj = _Sub(); sub_obj.orga_urls = SimpleNamespace(base='/orga/sub/1', comments='/orga/sub/1/comments', …; sub_obj.title = 'My Talk' (+31 thiết lập) | assert (str(text), url, str(link_text)) == expected; assert log_mod.activitylog_object_parts(SimpleNamespace(content_object=EmptyStr())) == ('', '/generic/1', '/g…; assert log_mod.activitylog_object_parts(SimpleNamespac… | L508→L509 (Đúng); L508→L512 (Sai); L512→L513 (Đúng); L512→L519 (Sai); L519→L520 (Đúng); L519→L523 (Sai); L523→L524 (Đúng); L523→L527 (Sai); L527→L528 (Đúng); L527→L531 (Sai); L531→L532 (Đúng); L531→L538 (Sai); L532→L533 (Đúng); L532→L535 (Sai); L538→L539 (Đúng); L538→L541 (Sai); L541→L542 (Đúng); L541→L545 (Sai); L545→L546 (Đúng); L545→L549 (Sai); L549→L550 (Đúng); L549→L553 (Sai); L553→L554 (Đúng); L553→L557 (Sai); L557→L558 (Đúng); L557→L559 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_005_activitylog_object_parts.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_005_activitylog_object_parts.py
# U045 (activitylog_object_parts) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import FieldDoesNotExist
from django.db.models import CharField, ForeignKey, ManyToManyField
from django.db.models.fields.related import ManyToOneRel
from pretalx.common import log as log_mod


pytestmark = pytest.mark.unit


def test_activitylog_object_parts_covers_all_model_and_fallback_branches(monkeypatch):
    class _Sub:
        pass

    class _SubComment:
        pass

    class _Review:
        pass

    class _Question:
        pass

    class _AnswerOption:
        pass

    class _Answer:
        pass

    class _CfP:
        pass

    class _MailTemplate:
        pass

    class _QueuedMail:
        pass

    class _SpeakerProfile:
        pass

    class _Event:
        pass

    monkeypatch.setattr(log_mod, "Submission", _Sub)
    monkeypatch.setattr(log_mod, "SubmissionComment", _SubComment)
    monkeypatch.setattr(log_mod, "Review", _Review)
    monkeypatch.setattr(log_mod, "Question", _Question)
    monkeypatch.setattr(log_mod, "AnswerOption", _AnswerOption)
    monkeypatch.setattr(log_mod, "Answer", _Answer)
    monkeypatch.setattr(log_mod, "CfP", _CfP)
    monkeypatch.setattr(log_mod, "MailTemplate", _MailTemplate)
    monkeypatch.setattr(log_mod, "QueuedMail", _QueuedMail)
    monkeypatch.setattr(log_mod, "SpeakerProfile", _SpeakerProfile)
    monkeypatch.setattr(log_mod, "Event", _Event)
    monkeypatch.setattr(log_mod, "_submission_label_text", lambda sub: "Proposal")

    sub_obj = _Sub()
    sub_obj.orga_urls = SimpleNamespace(
        base="/orga/sub/1", comments="/orga/sub/1/comments", reviews="/orga/sub/1/reviews"
    )
    sub_obj.title = "My Talk"

    sub_comment = _SubComment()
    sub_comment.submission = sub_obj
    sub_comment.pk = 7

    review = _Review()
    review.submission = sub_obj

    question = _Question()
    question.urls = SimpleNamespace(base="/orga/q/1")
    question.question = "Bio?"

    answer_option = _AnswerOption()
    answer_option.question = question

    answer_with_sub = _Answer()
    answer_with_sub.submission = sub_obj
    answer_with_sub.question = question

    answer_without_sub = _Answer()
    answer_without_sub.submission = None
    answer_without_sub.question = question

    cfp = _CfP()
    cfp.urls = SimpleNamespace(text="/orga/cfp")

    mail_tpl = _MailTemplate()
    mail_tpl.urls = SimpleNamespace(base="/orga/tpl/1")
    mail_tpl.subject = "Welcome"

    queued_mail = _QueuedMail()
    queued_mail.urls = SimpleNamespace(base="/orga/mail/1")
    queued_mail.subject = "Hello"

    speaker = _SpeakerProfile()
    speaker.orga_urls = SimpleNamespace(base="/orga/speaker/1")
    speaker.get_display_name = lambda: "Ada"

    event = _Event()
    event.orga_urls = SimpleNamespace(base="/orga/event")
    event.name = "PyCon"

    cases = [
        (sub_obj, ("Proposal", "/orga/sub/1", "My Talk")),
        (sub_comment, ("Proposal", "/orga/sub/1/comments#comment-7", "My Talk")),
        (review, ("Proposal", "/orga/sub/1/reviews", "My Talk")),
        (question, ("Custom field", "/orga/q/1", "Bio?")),
        (answer_option, ("Custom field", "/orga/q/1", "Bio?")),
        (answer_with_sub, ("Response to custom field", "/orga/sub/1", "Bio?")),
        (answer_without_sub, ("Response to custom field", "/orga/q/1", "Bio?")),
        (cfp, ("", "/orga/cfp", "Call for Proposals")),
        (mail_tpl, ("Email template", "/orga/tpl/1", "Welcome")),
        (queued_mail, ("Email", "/orga/mail/1", "Hello")),
        (speaker, ("Speaker", "/orga/speaker/1", "Ada")),
        (event, ("Event", "/orga/event", "PyCon")),
    ]

    for obj, expected in cases:
        text, url, link_text = log_mod.activitylog_object_parts(
            SimpleNamespace(content_object=obj)
        )
        assert (str(text), url, str(link_text)) == expected

    # Generic fallback with URL and empty str(obj) -> link_text falls back to url
    class EmptyStr:
        def __str__(self):
            return ""

    monkeypatch.setattr(
        log_mod, "generic_object_url", lambda o: "/generic/1" if isinstance(o, EmptyStr) else ""
    )
    assert log_mod.activitylog_object_parts(SimpleNamespace(content_object=EmptyStr())) == (
        "",
        "/generic/1",
        "/generic/1",
    )
    assert log_mod.activitylog_object_parts(SimpleNamespace(content_object="other")) == (
        "",
        "",
        "",
    )
```
