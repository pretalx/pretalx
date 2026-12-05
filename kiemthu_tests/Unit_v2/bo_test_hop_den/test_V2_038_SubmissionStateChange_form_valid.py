"""V2-038 (SubmissionStateChange.form_valid) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self._target vs self.object.state, form.cleaned_data['pending'], self.object.pending_state (khi _target == state và pending=False), Kết quả self.do(...), Cặp chuyển trạng thái (current, new_state) & pending_emails.exists() (khi pending=False)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.db import transaction

from pretalx.common.exceptions import SubmissionError

from pretalx.orga.views import submission as sub_views

from pretalx.orga.views.submission import SubmissionStateChange

from pretalx.submission.models import SubmissionStates

pytestmark = pytest.mark.unit

@pytest.fixture
def msg_log(monkeypatch):
    log = []
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)
    monkeypatch.setattr(sub_views.messages, "info", lambda req, m: log.append(("info", str(m))))
    monkeypatch.setattr(sub_views.messages, "error", lambda req, m: log.append(("error", str(m))))
    monkeypatch.setattr(sub_views.messages, "warning", lambda req, m: log.append(("warning", str(m))))
    monkeypatch.setattr(sub_views, "mail_template_by_role", lambda ev, role: f"tpl:{role}")
    return log

def _make_view(*, state, target, pending_state=None, do_error=None, pending_emails_exist=False):
    obj = SimpleNamespace(
        state=state,
        pending_state=pending_state,
        speakers=SimpleNamespace(all=lambda: []),
    )
    do_calls = []

    def _do(pending=False):
        do_calls.append(pending)
        if do_error:
            raise do_error
        if not pending:
            obj.state = target

    event = SimpleNamespace(
        queued_mails=SimpleNamespace(
            filter=lambda **kw: SimpleNamespace(exists=lambda: pending_emails_exist)
        )
    )
    view = SimpleNamespace(
        _target=target,
        object=obj,
        request=SimpleNamespace(event=event),
        do=_do,
        do_calls=do_calls,
        get_success_url=lambda: "/success/",
    )
    return view

def test_V2_038_BB_01_same_state_pending_true(msg_log):
    view = _make_view(state=SubmissionStates.ACCEPTED, target=SubmissionStates.ACCEPTED)
    resp = SubmissionStateChange.form_valid(view, SimpleNamespace(cleaned_data={"pending": True}))
    assert resp["Location"] == "/success/"
    assert view.do_calls == []
    assert len(msg_log) == 1 and msg_log[0][0] == "info"

def test_V2_038_BB_02_same_state_pending_false_no_pending_state(msg_log):
    view = _make_view(
        state=SubmissionStates.ACCEPTED,
        target=SubmissionStates.ACCEPTED,
        pending_state=None,
    )
    resp = SubmissionStateChange.form_valid(view, SimpleNamespace(cleaned_data={"pending": False}))
    assert resp["Location"] == "/success/"
    assert view.do_calls == []
    assert msg_log == []

def test_V2_038_BB_03_same_state_pending_false_with_pending_state(msg_log):
    view = _make_view(
        state=SubmissionStates.ACCEPTED,
        target=SubmissionStates.ACCEPTED,
        pending_state=SubmissionStates.REJECTED,
    )
    resp = SubmissionStateChange.form_valid(view, SimpleNamespace(cleaned_data={"pending": False}))
    assert resp["Location"] == "/success/"
    assert view.do_calls == [False]
    assert msg_log == []

def test_V2_038_BB_04_do_raises_submission_error(msg_log):
    view = _make_view(
        state=SubmissionStates.SUBMITTED,
        target=SubmissionStates.ACCEPTED,
        do_error=SubmissionError("fail"),
    )
    resp = SubmissionStateChange.form_valid(view, SimpleNamespace(cleaned_data={"pending": False}))
    assert resp["Location"] == "/success/"
    assert msg_log == [("error", "fail")]

def test_V2_038_BB_05_different_state_pending_true(msg_log):
    view = _make_view(state=SubmissionStates.SUBMITTED, target=SubmissionStates.ACCEPTED)
    resp = SubmissionStateChange.form_valid(view, SimpleNamespace(cleaned_data={"pending": True}))
    assert resp["Location"] == "/success/"
    assert view.do_calls == [True]
    assert msg_log == []

def test_V2_038_BB_06_accepted_to_rejected_with_pending_emails(msg_log):
    view = _make_view(
        state=SubmissionStates.ACCEPTED,
        target=SubmissionStates.REJECTED,
        pending_emails_exist=True,
    )
    resp = SubmissionStateChange.form_valid(view, SimpleNamespace(cleaned_data={"pending": False}))
    assert resp["Location"] == "/success/"
    assert len(msg_log) == 1 and msg_log[0][0] == "warning"

def test_V2_038_BB_07_rejected_to_accepted_no_pending_emails(msg_log):
    view = _make_view(
        state=SubmissionStates.REJECTED,
        target=SubmissionStates.ACCEPTED,
        pending_emails_exist=False,
    )
    resp = SubmissionStateChange.form_valid(view, SimpleNamespace(cleaned_data={"pending": False}))
    assert resp["Location"] == "/success/"
    assert msg_log == []
