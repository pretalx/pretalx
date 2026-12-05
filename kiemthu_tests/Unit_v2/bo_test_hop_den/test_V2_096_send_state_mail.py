"""V2-096 (send_state_mail) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): submission.sorted_speakers
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): submission.state, speaker.user_id
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.mail.enums import MailTemplateRoles
from pretalx.submission.domain import submission as sub_module
from pretalx.submission.domain.submission import send_state_mail
from pretalx.submission.enums import SubmissionStates

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

@pytest.fixture
def mail_stubs(monkeypatch):
    tpl = SimpleNamespace(pk=1)
    by_role = MagicMock(return_value=tpl)
    render = MagicMock(side_effect=lambda template, locale, context_kwargs: SimpleNamespace(template=template, locale=locale, context=context_kwargs))
    save_draft = MagicMock()
    recipient_cls = MagicMock(side_effect=lambda spk: ("recipient", spk))

    monkeypatch.setattr(sub_module, "mail_template_by_role", by_role)
    monkeypatch.setattr(sub_module, "render_template_to_mail", render)
    monkeypatch.setattr(sub_module, "save_draft", save_draft)
    monkeypatch.setattr(sub_module, "Recipient", recipient_cls)
    return SimpleNamespace(tpl=tpl, by_role=by_role, render=render, save_draft=save_draft, recipient_cls=recipient_cls)

def _make_submission(state, speakers):
    return SimpleNamespace(
        state=state,
        event=SimpleNamespace(slug="ev"),
        sorted_speakers=speakers,
        get_email_locale=MagicMock(side_effect=lambda loc: loc or "en"),
    )

def test_V2_096_BB_01_other_state_returns_early(mail_stubs):
    sub = _make_submission(SubmissionStates.SUBMITTED, [SimpleNamespace(user_id=1, effective_locale="en")])
    assert send_state_mail(sub) is None
    mail_stubs.by_role.assert_not_called()
    mail_stubs.render.assert_not_called()
    mail_stubs.save_draft.assert_not_called()

def test_V2_096_BB_02_accepted_sends_accept_template(mail_stubs):
    spk = SimpleNamespace(user_id=10, effective_locale="de")
    sub = _make_submission(SubmissionStates.ACCEPTED, [spk])

    send_state_mail(sub)

    mail_stubs.by_role.assert_called_once_with(sub.event, MailTemplateRoles.SUBMISSION_ACCEPT)
    mail_stubs.render.assert_called_once_with(
        mail_stubs.tpl,
        locale="de",
        context_kwargs={"submission": sub, "user": ("recipient", spk)},
    )
    mail_stubs.save_draft.assert_called_once()
    _, kwargs = mail_stubs.save_draft.call_args
    assert kwargs == {"to_speakers": [spk], "submissions": [sub]}

def test_V2_096_BB_03_rejected_sends_reject_template(mail_stubs):
    spk = SimpleNamespace(user_id=20, effective_locale="en")
    sub = _make_submission(SubmissionStates.REJECTED, [spk])

    send_state_mail(sub)

    mail_stubs.by_role.assert_called_once_with(sub.event, MailTemplateRoles.SUBMISSION_REJECT)
    mail_stubs.render.assert_called_once()
    mail_stubs.save_draft.assert_called_once()

def test_V2_096_BB_04_managed_speaker_is_skipped(mail_stubs):
    spk = SimpleNamespace(user_id=None, effective_locale="en")
    sub = _make_submission(SubmissionStates.ACCEPTED, [spk])

    send_state_mail(sub)

    mail_stubs.by_role.assert_called_once()
    mail_stubs.render.assert_not_called()
    mail_stubs.save_draft.assert_not_called()

def test_V2_096_BB_05_mixed_managed_and_regular_speakers(mail_stubs):
    managed = SimpleNamespace(user_id=None, effective_locale="en")
    regular = SimpleNamespace(user_id=5, effective_locale="fr")
    sub = _make_submission(SubmissionStates.REJECTED, [managed, regular])

    send_state_mail(sub)

    mail_stubs.by_role.assert_called_once_with(sub.event, MailTemplateRoles.SUBMISSION_REJECT)
    mail_stubs.render.assert_called_once()
    mail_stubs.save_draft.assert_called_once()
    assert mail_stubs.save_draft.call_args.kwargs["to_speakers"] == [regular]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.fixture
def mail_stubs_bva(monkeypatch):
    by_role = MagicMock(return_value=SimpleNamespace(pk=1))
    render = MagicMock(return_value=SimpleNamespace(id="m"))
    save_draft = MagicMock()
    monkeypatch.setattr(sub_module, "mail_template_by_role", by_role)
    monkeypatch.setattr(sub_module, "render_template_to_mail", render)
    monkeypatch.setattr(sub_module, "save_draft", save_draft)
    monkeypatch.setattr(sub_module, "Recipient", lambda spk: spk)
    return SimpleNamespace(by_role=by_role, render=render, save_draft=save_draft)

def _make_sub(speakers):
    return SimpleNamespace(
        state=SubmissionStates.ACCEPTED,
        event=SimpleNamespace(slug="ev"),
        sorted_speakers=speakers,
        get_email_locale=lambda loc: loc,
    )

def test_V2_096_BB_06_zero_speakers(mail_stubs_bva):
    send_state_mail(_make_sub([]))
    mail_stubs_bva.by_role.assert_called_once()
    assert mail_stubs_bva.render.call_count == 0
    assert mail_stubs_bva.save_draft.call_count == 0

def test_V2_096_BB_07_one_speaker(mail_stubs_bva):
    spk1 = SimpleNamespace(user_id=1, effective_locale="en")
    send_state_mail(_make_sub([spk1]))
    assert mail_stubs_bva.render.call_count == 1
    assert mail_stubs_bva.save_draft.call_count == 1

def test_V2_096_BB_08_two_speakers(mail_stubs_bva):
    spk1 = SimpleNamespace(user_id=1, effective_locale="en")
    spk2 = SimpleNamespace(user_id=2, effective_locale="de")
    send_state_mail(_make_sub([spk1, spk2]))
    assert mail_stubs_bva.render.call_count == 2
    assert mail_stubs_bva.save_draft.call_count == 2
