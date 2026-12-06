# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-096` (`send_state_mail`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/domain/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_096_send_state_mail.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách diễn giả (`submission.sorted_speakers`) | Số lượng phần tử (bước nhảy 1) | 3 diễn giả | `0` (biên rỗng, không thể < 0), `1` (cận biên `0+1`), `2` (cận biên `0+2`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trạng thái bài nộp (`submission.state`), Mã tài khoản diễn giả (`speaker.user_id`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Trạng thái bài nộp (`submission.state`) | P1: SubmissionStates.ACCEPTED → mẫu SUBMISSION_ACCEPT; P2: SubmissionStates.REJECTED → mẫu SUBMISSION_REJECT; P3: trạng thái khác (vd. SUBMITTED, CONFIRMED) → thoát sớm, không gửi mail | — |
| Danh sách diễn giả (`submission.sorted_speakers`) | P1: danh sách rỗng ([]); P2: danh sách không rỗng (≥1 diễn giả) | — |
| Mã tài khoản diễn giả (`speaker.user_id`) | P1: có user_id (truthy) → tạo và lưu nháp; P2: None / falsy (diễn giả quản lý hộ) → bỏ qua | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-096-BB-01` | Phân hoạch | state: P3 (SUBMITTED) | submission.state=SubmissionStates.SUBMITTED | send_state_mail(submission) | Trả về None, không gọi mail_template_by_role, render_template_to_mail, save_draft | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-02` | Phân hoạch | state: P1 (ACCEPTED); sorted_speakers: P2; user_id: P1 | 1 diễn giả có user_id=10 | send_state_mail(submission) | Gọi mail_template_by_role(event, SUBMISSION_ACCEPT), render mail với locale/context đúng và gọi save_draft 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-03` | Phân hoạch | state: P2 (REJECTED); sorted_speakers: P2; user_id: P1 | 1 diễn giả có user_id=20 | send_state_mail(submission) | Gọi mail_template_by_role(event, SUBMISSION_REJECT), render mail và gọi save_draft 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-04` | Phân hoạch | state: P1 (ACCEPTED); sorted_speakers: P2; user_id: P2 (None) | 1 diễn giả managed (user_id=None) | send_state_mail(submission) | Gọi mail_template_by_role, bỏ qua diễn giả, không gọi render_template_to_mail và save_draft | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-05` | Phân hoạch | state: P2 (REJECTED); sorted_speakers: P2; user_id: hỗn hợp P1 & P2 | 2 diễn giả: [spk_managed(user_id=None), spk_real(user_id=5)] | send_state_mail(submission) | Bỏ qua spk_managed, chỉ render và gọi save_draft 1 lần cho spk_real | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-06` | Biên | len(submission.sorted_speakers) == 0 (vòng lặp 0 lần) | state=ACCEPTED, sorted_speakers=[] | send_state_mail(submission) | Gọi mail_template_by_role, 0 lần gọi render_template_to_mail và save_draft | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-07` | Cận biên | len(submission.sorted_speakers) == 1 (0 + 1, vòng lặp 1 lần) | state=ACCEPTED, sorted_speakers=[spk1(user_id=1)] | send_state_mail(submission) | Gọi render_template_to_mail và save_draft đúng 1 lần cho spk1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-08` | Cận biên | len(submission.sorted_speakers) == 2 (1 + 1, vòng lặp 2 lần) | state=ACCEPTED, sorted_speakers=[spk1(user_id=1), spk2(user_id=2)] | send_state_mail(submission) | Gọi render_template_to_mail và save_draft đúng 2 lần cho spk1, spk2 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_096_send_state_mail.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_096_send_state_mail.py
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
```
