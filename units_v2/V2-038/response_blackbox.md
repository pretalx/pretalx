# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-038` (`SubmissionStateChange.form_valid`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_038_SubmissionStateChange_form_valid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Không có biến mang biên số | — | — | Chỉ áp dụng phân hoạch ở Mục 2 |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Trạng thái đích (self._target) | P1: Trùng trạng thái hiện tại của bài nộp; P2: Khác trạng thái hiện tại (chuyển qua lại giữa ACCEPTED và REJECTED); P3: Khác trạng thái hiện tại (cặp chuyển trạng thái khác) | — |
| Cờ lưu trạng thái chờ (pending) | P1: Bật (True); P2: Tắt (False) | — |
| Trạng thái chờ hiện có (pending_state) | P1: Có giá trị (khi trùng trạng thái và pending=False vẫn gọi self.do); P2: Rỗng hoặc None (thoát sớm) | — |
| Kết quả thực thi chuyển trạng thái (self.do) | P1: Thành công | P2: Ném lỗi SubmissionError → ghi messages.error |
| Email nháp liên quan (pending_emails) | P1: Có ít nhất 1 email nháp → ghi messages.warning khi chuyển ACCEPTED↔REJECTED; P2: Không có email nháp → không cảnh báo | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-038-BB-01` | Phân hoạch | self._target: P1; pending: P1 | state=ACCEPTED, _target=ACCEPTED | form.cleaned_data={'pending': True} | Gọi messages.info, không gọi self.do, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-02` | Phân hoạch | self._target: P1; pending: P2; pending_state: P2 | state=ACCEPTED, _target=ACCEPTED, pending_state=None | form.cleaned_data={'pending': False} | Không gọi self.do, không ghi message, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-03` | Phân hoạch | self._target: P1; pending: P2; pending_state: P1 | state=ACCEPTED, _target=ACCEPTED, pending_state=REJECTED | form.cleaned_data={'pending': False} | Gọi self.do(pending=False), redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-04` | Phân hoạch | self._target: P3; self.do: P2 | state=SUBMITTED, _target=ACCEPTED, self.do ném SubmissionError('fail') | form.cleaned_data={'pending': False} | Gọi messages.error(..., 'fail'), redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-05` | Phân hoạch | self._target: P3; pending: P1; self.do: P1 | state=SUBMITTED, _target=ACCEPTED | form.cleaned_data={'pending': True} | Gọi self.do(pending=True), không kiểm tra mail, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-06` | Phân hoạch | self._target: P2; pending: P2; pending_emails: P1 | state=ACCEPTED -> REJECTED, pending_emails.exists() == True | form.cleaned_data={'pending': False} | Gọi messages.warning, redirect success_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-038-BB-07` | Phân hoạch | self._target: P2; pending: P2; pending_emails: P2 | state=REJECTED -> ACCEPTED, pending_emails.exists() == False | form.cleaned_data={'pending': False} | Không gọi messages.warning, redirect success_url | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_038_SubmissionStateChange_form_valid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_038_SubmissionStateChange_form_valid.py
"""V2-038 (SubmissionStateChange.form_valid) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): trạng thái đích (self._target), cờ lưu trạng thái chờ (pending), trạng thái chờ hiện có (pending_state), kết quả thực thi chuyển trạng thái (self.do), email nháp liên quan (pending_emails)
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
```
