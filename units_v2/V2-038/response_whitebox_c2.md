# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-038` (`SubmissionStateChange.form_valid`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/submission.py` (dòng 254–305)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_038_SubmissionStateChange_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 21`, `V(G) = 8`, `C2 = 12/12 (100.0%)`)
- Số ca kiểm thử thực tế: **7 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-038-WB-01 | `START → 1 → 2 → 3 → EXIT` | L256→L257 (Đúng); L257→L258 (Đúng) |
| P2 | V2-038-WB-02 | `START → 1 → 2 → 4 → 5 → EXIT` | L256→L257 (Đúng); L257→L265 (Sai); L265→L266 (Đúng) |
| P3 | V2-038-WB-03 | `START → 1 → 2 → 4 → 6 → 8 → 10 → 13 → EXIT` | L256→L257 (Đúng); L257→L265 (Sai); L265→L268 (Sai); L275→L278 (Sai); L292→L305 (Sai) |
| P4 | V2-038-WB-04 | `START → 1 → 6 → 7 → EXIT` | L256→L268 (Sai) |
| P5 | V2-038-WB-05 | `START → 1 → 6 → 8 → 9 → EXIT` | L256→L268 (Sai); L275→L276 (Đúng) |
| P6 | V2-038-WB-06 | `START → 1 → 6 → 8 → 10 → 11 → 12 → 13 → EXIT` | L256→L268 (Sai); L275→L278 (Sai); L292→L293 (Đúng); L298→L299 (Đúng) |
| P7 | V2-038-WB-07 | `START → 1 → 6 → 8 → 10 → 11 → 13 → EXIT` | L256→L268 (Sai); L275→L278 (Sai); L292→L293 (Đúng); L298→L305 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-038-WB-01 | P1 | `test_c2_L256_true_L257_true` | v = _make_view(state=SubmissionStates.ACCEPTED, target=SubmissionStates.ACCEPTED); SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={'pending': True})) | assert msg_log[0][0] == 'info' | L256→L257 (Đúng); L257→L258 (Đúng) | Pass |
| V2-038-WB-02 | P2 | `test_c2_L256_true_L257_false_L265_true` | v = _make_view(state=SubmissionStates.ACCEPTED, target=SubmissionStates.ACCEPTED, pending…; resp = SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={'pending': False… | assert resp['Location'] == '/ok/'; assert msg_log == [] | L256→L257 (Đúng); L257→L265 (Sai); L265→L266 (Đúng) | Pass |
| V2-038-WB-03 | P3 | `test_c2_L256_true_L265_false_L275_false_L292_false` | v = _make_view(state=SubmissionStates.ACCEPTED, target=SubmissionStates.ACCEPTED, pending…; resp = SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={'pending': False… | assert resp['Location'] == '/ok/'; assert msg_log == [] | L256→L257 (Đúng); L257→L265 (Sai); L265→L268 (Sai); L275→L278 (Sai); L292→L305 (Sai) | Pass |
| V2-038-WB-04 | P4 | `test_c2_L256_false_except_submission_error` | v = _make_view(state=SubmissionStates.SUBMITTED, target=SubmissionStates.ACCEPTED, do_err…; SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={'pending': False})) | assert msg_log == [('error', 'err')] | L256→L268 (Sai) | Pass |
| V2-038-WB-05 | P5 | `test_c2_L256_false_L275_true` | v = _make_view(state=SubmissionStates.SUBMITTED, target=SubmissionStates.ACCEPTED); resp = SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={'pending': True}… | assert resp['Location'] == '/ok/'; assert msg_log == [] | L256→L268 (Sai); L275→L276 (Đúng) | Pass |
| V2-038-WB-06 | P6 | `test_c2_L292_true_L298_true` | v = _make_view(state=SubmissionStates.ACCEPTED, target=SubmissionStates.REJECTED, pending…; SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={'pending': False})) | assert msg_log[0][0] == 'warning' | L256→L268 (Sai); L275→L278 (Sai); L292→L293 (Đúng); L298→L299 (Đúng) | Pass |
| V2-038-WB-07 | P7 | `test_c2_L292_true_L298_false` | v = _make_view(state=SubmissionStates.REJECTED, target=SubmissionStates.ACCEPTED, pending…; SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={'pending': False})) | assert msg_log == [] | L256→L268 (Sai); L275→L278 (Sai); L292→L293 (Đúng); L298→L305 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_038_SubmissionStateChange_form_valid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_038_SubmissionStateChange_form_valid.py
# V2-038 (SubmissionStateChange.form_valid) — Bộ test Hộp trắng (C2)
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

    def _do(pending=False):
        if do_error:
            raise do_error
        if not pending:
            obj.state = target

    event = SimpleNamespace(
        queued_mails=SimpleNamespace(
            filter=lambda **kw: SimpleNamespace(exists=lambda: pending_emails_exist)
        )
    )
    return SimpleNamespace(
        _target=target,
        object=obj,
        request=SimpleNamespace(event=event),
        do=_do,
        get_success_url=lambda: "/ok/",
    )


def test_c2_L256_true_L257_true(msg_log):
    """Phủ nhánh: L256->L257 (Đúng), L257->L258 (Đúng)."""
    v = _make_view(state=SubmissionStates.ACCEPTED, target=SubmissionStates.ACCEPTED)
    SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={"pending": True}))
    assert msg_log[0][0] == "info"


def test_c2_L256_true_L257_false_L265_true(msg_log):
    """Phủ nhánh: L256->L257 (Đúng), L257->L265 (Sai), L265->L266 (Đúng)."""
    v = _make_view(state=SubmissionStates.ACCEPTED, target=SubmissionStates.ACCEPTED, pending_state=None)
    resp = SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={"pending": False}))
    assert resp["Location"] == "/ok/"
    assert msg_log == []


def test_c2_L256_true_L265_false_L275_false_L292_false(msg_log):
    """Phủ nhánh: L265->L268 (Sai), L275->L278 (Sai), L292->L305 (Sai)."""
    v = _make_view(
        state=SubmissionStates.ACCEPTED,
        target=SubmissionStates.ACCEPTED,
        pending_state=SubmissionStates.REJECTED,
    )
    resp = SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={"pending": False}))
    assert resp["Location"] == "/ok/"
    assert msg_log == []


def test_c2_L256_false_except_submission_error(msg_log):
    """Phủ nhánh: L256->L268 (Sai), except SubmissionError."""
    v = _make_view(
        state=SubmissionStates.SUBMITTED,
        target=SubmissionStates.ACCEPTED,
        do_error=SubmissionError("err"),
    )
    SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={"pending": False}))
    assert msg_log == [("error", "err")]


def test_c2_L256_false_L275_true(msg_log):
    """Phủ nhánh: L256->L268 (Sai), L275->L276 (Đúng)."""
    v = _make_view(state=SubmissionStates.SUBMITTED, target=SubmissionStates.ACCEPTED)
    resp = SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={"pending": True}))
    assert resp["Location"] == "/ok/"
    assert msg_log == []


def test_c2_L292_true_L298_true(msg_log):
    """Phủ nhánh: L292->L293 (Đúng), L298->L299 (Đúng)."""
    v = _make_view(
        state=SubmissionStates.ACCEPTED,
        target=SubmissionStates.REJECTED,
        pending_emails_exist=True,
    )
    SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={"pending": False}))
    assert msg_log[0][0] == "warning"


def test_c2_L292_true_L298_false(msg_log):
    """Phủ nhánh: L292->L293 (Đúng), L298->L305 (Sai)."""
    v = _make_view(
        state=SubmissionStates.REJECTED,
        target=SubmissionStates.ACCEPTED,
        pending_emails_exist=False,
    )
    SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={"pending": False}))
    assert msg_log == []
```
